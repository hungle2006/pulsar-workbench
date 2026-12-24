//! Windows-only native dialog and tunnel manager. No PowerShell/WPF,
//! no remote credential/approval calls, and no exposure of secret contents.
use super::*;
use base64::{engine::general_purpose::STANDARD, Engine as _};
use serde::{Deserialize,Serialize};
use std::{fs::{self,File,OpenOptions},io::{Read,Write},path::{Path,Component},process::{Command,Stdio},os::windows::{fs::MetadataExt,process::CommandExt},ptr::{null,null_mut}};
use windows_sys::Win32::{
    Foundation::*,
    Graphics::Gdi::{GetStockObject,DEFAULT_GUI_FONT},
    Security::{Credentials::*,Cryptography::*},
    System::{Diagnostics::ToolHelp::*,LibraryLoader::GetModuleHandleW,Threading::*,Time::FileTimeToSystemTime},
    UI::{WindowsAndMessaging::*,Shell::ShellExecuteW},
};
use zeroize::{Zeroize,Zeroizing};
type R<T>=Result<T,&'static str>;
const BIN_SHA:&str="a247a5b2fb67c18ea9633932ef61d001c451e73a49af51aaf164a0b77d24bc72";
const CREATE_NO_WINDOW_FLAG:u32=0x08000000;

fn wide(s:&str)->Vec<u16>{s.encode_utf16().chain(Some(0)).collect()}
fn utf(v:&[u16])->String{String::from_utf16_lossy(&v[..v.iter().position(|x|*x==0).unwrap_or(v.len())])}
fn yes(s:&str)->bool{unsafe{MessageBoxW(null_mut(),wide(s).as_ptr(),wide("Pulsar").as_ptr(),MB_YESNO|MB_ICONQUESTION|MB_DEFBUTTON2|MB_SETFOREGROUND|MB_TOPMOST)==IDYES}}
fn info(s:&str){unsafe{MessageBoxW(null_mut(),wide(s).as_ptr(),wide("Pulsar").as_ptr(),MB_OK|MB_ICONINFORMATION|MB_SETFOREGROUND|MB_TOPMOST);}}
fn tr(vi:&str,en:&str)->String {
    let p=std::env::home_dir().map(|p|p.join(".config/pulsar-workbench/deskdive.toml"));
    let lang=p.and_then(|p|fs::read_to_string(p).ok()).and_then(|s|toml::from_str::<toml::Value>(&s).ok()).and_then(|t|t.get("ui")?.get("locale")?.as_str().map(str::to_owned));
    if lang.is_some_and(|s|s.eq_ignore_ascii_case("vi")||s.to_ascii_lowercase().starts_with("vi-")){vi.into()}else{en.into()}
}
fn safe(root:&Path,rel:&str)->R<PathBuf>{
    let rel=Path::new(rel);
    if !rel.components().all(|x|matches!(x,Component::Normal(_))){return Err("Unsafe local path")}
    let mut p=root.to_path_buf();
    if fs::symlink_metadata(&p).map_err(|_|"Project unavailable")?.file_attributes()&0x400!=0{return Err("Project link refused")}
    for c in rel.components(){p.push(c.as_os_str());match fs::symlink_metadata(&p){Ok(m) if m.file_attributes()&0x400!=0=>return Err("Linked local path refused"),Ok(_)=>{},Err(e) if e.kind()==std::io::ErrorKind::NotFound=>{},Err(_)=>return Err("Local path unavailable")}}
    Ok(p)
}
fn read(root:&Path,rel:&str,limit:u64)->R<Vec<u8>>{
    let p=safe(root,rel)?;let m=fs::metadata(&p).map_err(|_|"File missing")?;
    if !m.is_file()||m.len()>limit{return Err("Invalid file size")}
    let mut out=Vec::new();File::open(p).map_err(|_|"Read failed")?.take(limit+1).read_to_end(&mut out).map_err(|_|"Read failed")?;
    if out.len() as u64>limit{return Err("File too large")}Ok(out)
}
fn pinned(root:&Path,rel:&str,limit:u64,sha:&str)->R<PathBuf>{if digest(&read(root,rel,limit)?)!=sha{return Err("File hash mismatch")}safe(root,rel)}
fn write_atomic(root:&Path,rel:&str,data:&[u8])->R<()>{
    let dst=safe(root,rel)?;let parent=dst.parent().ok_or("Invalid file parent")?;
    let tmp=parent.join(format!(".pulse-{}.tmp",uuid::Uuid::new_v4()));
    let result=(||{let mut f=OpenOptions::new().write(true).create_new(true).open(&tmp).map_err(|_|"Write failed")?;f.write_all(data).map_err(|_|"Write failed")?;f.sync_all().map_err(|_|"Flush failed")?;drop(f);fs::rename(&tmp,&dst).map_err(|_|"Replace failed")})();
    if tmp.exists(){let _=fs::remove_file(tmp);}result
}
struct Handle(HANDLE);impl Drop for Handle{fn drop(&mut self){if !self.0.is_null()&&self.0!=INVALID_HANDLE_VALUE{unsafe{CloseHandle(self.0);}}}}
struct MutexGuard(Handle);impl Drop for MutexGuard{fn drop(&mut self){unsafe{ReleaseMutex(self.0.0);}}}
fn mutex()->R<MutexGuard>{
    let h=Handle(unsafe{CreateMutexW(null(),0,wide("Local\\PulseConnectionSettings").as_ptr())});
    if h.0.is_null(){return Err("Mutex unavailable")}
    let r=unsafe{WaitForSingleObject(h.0,0)};
    if r!=0&&r!=0x80{return Err("Close the older connection settings first")}
    Ok(MutexGuard(h))
}
#[derive(Serialize,Deserialize)]struct Saved{tunnel_id:String,protected_key:String}
#[derive(Serialize,Deserialize)]struct ProcessReceipt{pid:u32,started:String}
fn saved(root:&Path)->R<Saved>{
    let x:Saved=serde_json::from_slice(&read(root,"state/pulse-tunnel.dpapi.json",65536)?).map_err(|_|"Invalid saved config")?;
    if !valid_tunnel_id(&x.tunnel_id){return Err("Invalid saved tunnel ID")}Ok(x)
}
fn dpapi(bytes:&[u8],protect:bool)->R<Zeroizing<Vec<u8>>>{
    let mut input=Zeroizing::new(bytes.to_vec());
    let b=CRYPT_INTEGER_BLOB{cbData:input.len().try_into().map_err(|_|"Invalid key size")?,pbData:input.as_mut_ptr()};
    let mut out=CRYPT_INTEGER_BLOB::default();
    let ok=unsafe{if protect{CryptProtectData(&b,null(),null(),null(),null(),CRYPTPROTECT_UI_FORBIDDEN,&mut out)}else{CryptUnprotectData(&b,null_mut(),null(),null(),null(),CRYPTPROTECT_UI_FORBIDDEN,&mut out)}};
    if ok==0||out.pbData.is_null(){return Err("Windows key protection failed")}
    let data=unsafe{std::slice::from_raw_parts_mut(out.pbData,out.cbData as usize)};
    let result=Zeroizing::new(data.to_vec());data.zeroize();unsafe{LocalFree(out.pbData.cast());}Ok(result)
}
fn tunnel_pids()->R<Vec<u32>>{
    let snap=Handle(unsafe{CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS,0)});
    if snap.0==INVALID_HANDLE_VALUE{return Err("Process list unavailable")}
    let mut e=PROCESSENTRY32W::default(); e.dwSize=std::mem::size_of::<PROCESSENTRY32W>() as u32;
    let mut found=Vec::new();let mut ok=unsafe{Process32FirstW(snap.0,&mut e)};
    if ok==0{return Err("Process list unavailable")}
    while ok!=0{let name=utf(&e.szExeFile);if name.eq_ignore_ascii_case("tunnel-client.exe")||name.eq_ignore_ascii_case("tunnel-client-runtime.exe"){found.push(e.th32ProcessID);}ok=unsafe{Process32NextW(snap.0,&mut e)};}
    Ok(found)
}
fn process_time(h:HANDLE)->R<String>{
    let(mut c,mut e,mut k,mut u)=(FILETIME::default(),FILETIME::default(),FILETIME::default(),FILETIME::default());
    if unsafe{GetProcessTimes(h,&mut c,&mut e,&mut k,&mut u)}==0{return Err("Process identity unavailable")}
    let mut st=SYSTEMTIME::default();if unsafe{FileTimeToSystemTime(&c,&mut st)}==0{return Err("Process start unavailable")}
    let ticks=(u64::from(c.dwHighDateTime)<<32)|u64::from(c.dwLowDateTime);
    Ok(format!("{:04}-{:02}-{:02}T{:02}:{:02}:{:02}.{:07}Z",st.wYear,st.wMonth,st.wDay,st.wHour,st.wMinute,st.wSecond,ticks%10_000_000))
}
fn image_path(h:HANDLE)->R<String>{
    let mut buf=vec![0u16;32768];let mut size=buf.len() as u32;
    if unsafe{QueryFullProcessImageNameW(h,0,buf.as_mut_ptr(),&mut size)}==0{return Err("Process path unavailable")}
    Ok(String::from_utf16_lossy(&buf[..size as usize]))
}
fn managed(root:&Path,bin:&Path)->R<(Handle,ProcessReceipt)>{
    let rec:ProcessReceipt=serde_json::from_slice(&read(root,"state/pulse-tunnel-process.json",4096)?).map_err(|_|"Managed receipt missing")?;
    let h=Handle(unsafe{OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION|PROCESS_TERMINATE|PROCESS_SYNCHRONIZE,0,rec.pid)});
    if h.0.is_null()||!image_path(h.0)?.eq_ignore_ascii_case(&bin.to_string_lossy())||process_time(h.0)?!=rec.started{return Err("Tunnel not owned by Pulse")}
    Ok((h,rec))
}
fn secret_env(k:&str)->bool{
    let k=k.to_ascii_uppercase();["API_KEY","TOKEN","SECRET","PASSWORD","AUTHORIZATION"].iter().any(|v|k.contains(v))||
    ["TUNNEL_CLIENT_","CONTROL_PLANE_","MCP_"].iter().any(|v|k.starts_with(v))
}
fn tunnel_bin(root:&Path)->R<PathBuf>{pinned(root,"runtime/bin/tunnel/tunnel-client-runtime.exe",64*1024*1024,BIN_SHA)}
fn connect(root:&Path)->R<()>{
    let _m=mutex()?;let bin=tunnel_bin(root)?;
    if !tunnel_pids()?.is_empty(){return Err("A tunnel is already running; no duplicate")}
    if !yes(&tr("Kết nối Tunnel bằng khóa đã lưu? Không cấp quyền điều khiển.","Connect using the saved key? No desktop control is granted.")){return Ok(())}
    if !tunnel_pids()?.is_empty(){return Err("Another tunnel started")}
    let cfg=saved(root)?;let sealed=STANDARD.decode(cfg.protected_key).map_err(|_|"Invalid encrypted key")?;let plain=dpapi(&sealed,false)?;
    let key=Zeroizing::new(std::str::from_utf8(&plain).map_err(|_|"Invalid key")?.to_owned());if !valid_key(&key){return Err("Invalid saved key")}
    let server=safe(root,"PulsarEngine.exe")?;
    if !server.is_file(){return Err("Compiled MCP engine missing")}
    let health=safe(root,"state/pulse-tunnel-health.url")?;if health.exists(){fs::remove_file(&health).map_err(|_|"Old health file unavailable")?;}
    let mut c=Command::new(&bin);c.current_dir(root).args(["run","--health.listen-addr","127.0.0.1:0","--health.url-file"]).arg(&health).args(["--log.level","info"]);
    for (k,_) in std::env::vars_os(){if secret_env(&k.to_string_lossy()){c.env_remove(k);}}
    let mcp=format!("\"{}\"",server.to_string_lossy().replace('\\',"/"));
    c.env("CONTROL_PLANE_API_KEY",key.as_str()).env("CONTROL_PLANE_TUNNEL_ID",cfg.tunnel_id).env("MCP_COMMAND",mcp).creation_flags(CREATE_NO_WINDOW_FLAG).stdin(Stdio::null()).stdout(Stdio::null()).stderr(Stdio::null());
    let mut child=c.spawn().map_err(|_|"Tunnel start failed")?;drop(c);
    let h=Handle(unsafe{OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION,0,child.id())});
    if h.0.is_null(){let _=child.kill();return Err("Could not verify new tunnel")}
    let started=match process_time(h.0){Ok(v)=>v,Err(e)=>{let _=child.kill();return Err(e)}};
    let rec=ProcessReceipt{pid:child.id(),started};
    let data=serde_json::to_vec(&rec).map_err(|_|"Receipt error")?;
    if write_atomic(root,"state/pulse-tunnel-process.json",&data).is_err(){let _=child.kill();return Err("Could not store managed receipt")}
    Ok(())
}
fn disconnect(root:&Path)->R<()>{
    let _m=mutex()?;let bin=tunnel_bin(root)?;let (_,first)=managed(root,&bin)?;
    if !yes(&tr("Ngắt Tunnel do Pulse quản lý?","Disconnect the Pulse-managed tunnel?")){return Ok(())}
    let(h,again)=managed(root,&bin)?;if first.pid!=again.pid||first.started!=again.started{return Err("Tunnel changed")}
    if unsafe{TerminateProcess(h.0,0)}==0{return Err("Tunnel stop failed")}
    unsafe{WaitForSingleObject(h.0,3000);}Ok(())
}
fn edit_credentials(root:&Path)->R<()>{
    let _m=mutex()?;
    if !tunnel_pids()?.is_empty(){return Err("Disconnect the tunnel before editing its credentials")}
    let title=wide("Pulsar");let msg=wide(&tr("Nhập Tunnel ID vào ô User name và Runtime API key vào ô Password. Khóa chỉ lưu mã hóa tại máy.","Enter the Tunnel ID in User name and the Runtime API key in Password. It is stored encrypted locally."));
    let ui=CREDUI_INFOW{cbSize:std::mem::size_of::<CREDUI_INFOW>() as u32,hwndParent:null_mut(),pszMessageText:msg.as_ptr(),pszCaptionText:title.as_ptr(),hbmBanner:null_mut()};
    let mut user=vec![0u16;513];let mut pass=Zeroizing::new(vec![0u16;257]);let mut save=0;
    if let Ok(c)=saved(root){for (d,s) in user.iter_mut().zip(wide(&c.tunnel_id)){*d=s;}}
    let target=wide("Pulsar secure MCP tunnel");
    let result=unsafe{CredUIPromptForCredentialsW(&ui,target.as_ptr(),null(),0,user.as_mut_ptr(),user.len() as u32,pass.as_mut_ptr(),pass.len() as u32,&mut save,CREDUI_FLAGS_GENERIC_CREDENTIALS|CREDUI_FLAGS_DO_NOT_PERSIST|CREDUI_FLAGS_ALWAYS_SHOW_UI)};
    if result==1223{return Ok(())}if result!=0{return Err("Credential dialog failed")}
    let id=utf(&user);let key=Zeroizing::new(utf(&pass));pass.zeroize();
    if !valid_tunnel_id(&id)||!valid_key(&key){return Err("Invalid tunnel ID or runtime key")}
    if !yes(&tr("Lưu khóa mã hóa cho tài khoản Windows này?","Save the encrypted key for this Windows account?")){return Ok(())}
    let cfg=Saved{tunnel_id:id,protected_key:STANDARD.encode(dpapi(key.as_bytes(),true)?.as_slice())};
    write_atomic(root,"state/pulse-tunnel.dpapi.json",&serde_json::to_vec(&cfg).map_err(|_|"Config encoding failed")?)
}
fn forget(root:&Path)->R<()>{
    let _m=mutex()?;if !yes(&tr("Quên khóa đã lưu? Tunnel đang chạy không bị ngắt.","Forget stored key? Existing tunnel stays connected.")){return Ok(())}
    let p=safe(root,"state/pulse-tunnel.dpapi.json")?;if p.exists(){fs::remove_file(p).map_err(|_|"Could not forget key")?}Ok(())
}
fn local_open(path:&Path)->R<()>{
    let name=wide(&path.to_string_lossy());let ret=unsafe{ShellExecuteW(null_mut(),wide("open").as_ptr(),name.as_ptr(),null(),null(),SW_SHOWNORMAL)};
    if ret as isize<=32{return Err("Could not open target")}Ok(())
}
fn export(root:&Path)->R<()>{
    let cfg=saved(root)?;
    let template=read(root,"runtime/plugin-template/plugin.json",65536)?;
    let png=read(root,"runtime/plugin-template/assets/pulse.png",2*1024*1024)?;
    let mcp=serde_json::json!({"$schema":"https://agent-plugins.org/schemas/1.0.0/mcp.schema.json","mcpServers":{"pulse":{"type":"streamable-http","extensions":{"com.openai":{"tunnelId":cfg.tunnel_id,"auth":{"type":"none"}}}}}});
    let rel=format!("Inbox/pulsar-private-plugin-{}.zip",uuid::Uuid::new_v4().simple());let path=safe(root,&rel)?;
    let f=OpenOptions::new().create_new(true).write(true).open(&path).map_err(|_|"Could not create plugin archive")?;
    let result=(||{let mut zip=zip::ZipWriter::new(f);let options=zip::write::SimpleFileOptions::default().compression_method(zip::CompressionMethod::Stored);
    for (name,bytes) in [("plugin.json",template),("mcp.json",serde_json::to_vec_pretty(&mcp).map_err(|_|"Plugin format")?),("assets/pulse.png",png)]{zip.start_file(name,options).map_err(|_|"ZIP write failed")?;zip.write_all(&bytes).map_err(|_|"ZIP write failed")?;}zip.finish().map_err(|_|"ZIP finish failed")?;Ok(())})();
    if result.is_err(){let _=fs::remove_file(path);return result}local_open(&safe(root,"Inbox")?)
}


// Only invoked by an explicit click in the local native panel.
fn local_trial(root:&Path)->R<()>{
    let engine=safe(root,"PulsarEngine.exe")?;
    if !engine.is_file(){return Err("Compiled Pulsar engine missing")}
    let flag=if tr("vi","en")=="vi"{"--local-demo-vi"}else{"--local-demo"};
    let mut child=Command::new(&engine);
    child.current_dir(root).arg(flag).creation_flags(CREATE_NO_WINDOW_FLAG)
        .stdin(Stdio::null()).stdout(Stdio::null()).stderr(Stdio::null());
    for (k,_) in std::env::vars_os(){if secret_env(&k.to_string_lossy()){child.env_remove(k);}}
    let status=child.status().map_err(|_|"Local trial could not start")?;
    if !status.success(){return Err("Local trial did not complete")}
    Ok(())
}

pub(super) fn run(root:&Path,command:PulseCommand){
    use PulseCommand::*;
    let result=match command{
        Connect=>connect(root),Disconnect=>disconnect(root),Credentials=>edit_credentials(root),ForgetKey=>forget(root),
        TryLocal=>local_trial(root),
        OpenInbox=>safe(root,"Inbox").and_then(|p|local_open(&p)),
        OpenPlugins=>local_open(Path::new("https://chatgpt.com/plugins")),
        ExportPlugin=>export(root),
        ToggleStartup=>std::env::var_os("APPDATA").map(PathBuf::from).ok_or("Startup folder unavailable").and_then(|p|local_open(&p.join("Microsoft/Windows/Start Menu/Programs/Startup"))),
    };
    if let Err(e)=result{info(e)}
}
