//! Pulse's native settings actions. No MCP registration, arbitrary command,
//! remote confirmation or model execution. Only local native PanelAction uses this.
use crate::overlay::panel::PulseCommand;
use std::path::PathBuf;
use std::sync::atomic::{AtomicBool,Ordering};
static BUSY: AtomicBool=AtomicBool::new(false);
fn root()->Option<PathBuf>{
    let p=PathBuf::from(std::env::var_os("WAI_MCP_STATUS_FILE")?);
    let state=p.parent()?;
    let root=state.parent()?;
    if !p.is_absolute()||p.file_name()?.to_str()?!="island-health.json"||
       state.file_name()?.to_str()?!="state"||!root.file_name()?.to_str()?.eq_ignore_ascii_case("PulsarWorkbench"){return None}
    Some(root.to_owned())
}
pub(crate) fn available()->bool{cfg!(windows)&&root().is_some()}
pub(crate) fn dispatch(command:PulseCommand)->bool{
    if !available() || BUSY.swap(true,Ordering::AcqRel){return false}
    let result=std::thread::Builder::new().name("pulse-local-settings".into()).spawn(move||{
        struct Reset;impl Drop for Reset{fn drop(&mut self){BUSY.store(false,Ordering::Release);}}
        let _guard=Reset;
        #[cfg(windows)]
        if let Some(root)=root(){win::run(&root,command);}
        #[cfg(not(windows))]
        let _=command;
    });
    if result.is_err(){BUSY.store(false,Ordering::Release);return false}
    true
}
#[cfg(windows)]
mod win;

#[cfg(any(windows,test))]
fn valid_tunnel_id(id:&str)->bool{
    id.strip_prefix("tunnel_").is_some_and(|s|s.len()==32&&s.bytes().all(|b|b.is_ascii_lowercase()||b.is_ascii_digit()))
}
#[cfg(any(windows,test))]
fn valid_key(key:&str)->bool{
    key.strip_prefix("sk-").is_some_and(|s|(12..=509).contains(&s.len())&&s.bytes().all(|b|b.is_ascii_alphanumeric()||b==b'_'||b==b'-'))
}
#[cfg(any(windows,test))]
fn digest(bytes:&[u8])->String{
    ring::digest::digest(&ring::digest::SHA256,bytes).as_ref().iter().map(|b|format!("{b:02x}")).collect()
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]fn exact_scope(){assert!(valid_tunnel_id("tunnel_0123456789abcdef0123456789abcdef"));assert!(!valid_tunnel_id("tunnel_../abc"));assert!(!valid_tunnel_id("https://localhost"));assert!(valid_key("sk-abcdefghijklmnop"));assert!(!valid_key("sk-abc\npassword"));assert_eq!(digest(b"abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");}
}
