//! Optional, read-only status badge for the Windows AI Agent bridge.
//! A recent request timestamp is not a connection or control guarantee.
//! Filesystem reads happen off the native HUD/control thread.
use std::{
    fs::File,
    io::{Read,Write},
    net::{TcpStream,SocketAddr,Ipv4Addr},
    path::{Path, PathBuf},
    sync::{
        Arc,
        atomic::{AtomicBool, Ordering},
    },
    thread,
    time::{Duration, SystemTime, UNIX_EPOCH},
};

const MAX_BYTES: u64 = 256;
const RECENT_SECONDS: u64 = 60;
const PERIOD: Duration = Duration::from_secs(2);

#[derive(serde::Deserialize)]
struct Receipt {
    mcp_seen: u64,
}

fn recent(bytes: &[u8], now: u64) -> bool {
    if bytes.len() > MAX_BYTES as usize {
        return false;
    }
    serde_json::from_slice::<Receipt>(bytes)
        .ok()
        .and_then(|r| now.checked_sub(r.mcp_seen))
        .is_some_and(|age| age <= RECENT_SECONDS)
}

fn read_recent(path: &Path) -> bool {
    let Ok(now) = SystemTime::now().duration_since(UNIX_EPOCH) else {
        return false;
    };
    let Ok(file) = File::open(path) else {
        return false;
    };
    let mut bytes = Vec::with_capacity(MAX_BYTES as usize);
    if file.take(MAX_BYTES + 1).read_to_end(&mut bytes).is_err() {
        return false;
    }
    recent(&bytes, now.as_secs())
}

// Only the managed runtime's loopback Ready endpoint is queried. No credentials,
// redirects, arbitrary URLs or user data. A Ready receipt is not a control lease.
fn health_port(bytes:&[u8])->Option<u16>{
    let v=std::str::from_utf8(bytes).ok()?.trim();
    let port=v.strip_prefix("http://127.0.0.1:")?.trim_end_matches('/');
    if port.is_empty() || port.len()>5 || !port.bytes().all(|b|b.is_ascii_digit()){return None}
    port.parse::<u16>().ok().filter(|p|*p!=0)
}
fn tunnel_ready(path:&Path)->bool{
    let Ok(meta)=std::fs::symlink_metadata(path) else{return false};
    if !meta.is_file()||meta.len()>128||meta.file_type().is_symlink(){return false}
    #[cfg(windows)]{use std::os::windows::fs::MetadataExt;if meta.file_attributes()&0x400!=0{return false}}
    let Ok(file)=File::open(path) else{return false};
    let mut bytes=Vec::new();if file.take(129).read_to_end(&mut bytes).is_err()||bytes.len()>128{return false}
    let Some(port)=health_port(&bytes) else{return false};
    let address=SocketAddr::from((Ipv4Addr::LOCALHOST,port));
    let d=Duration::from_millis(300);
    let Ok(mut stream)=TcpStream::connect_timeout(&address,d) else{return false};
    if stream.set_read_timeout(Some(d)).is_err()||stream.set_write_timeout(Some(d)).is_err(){return false}
    if stream.write_all(b"GET /readyz HTTP/1.0\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n").is_err(){return false}
    let mut response=[0u8;128];let Ok(n)=stream.read(&mut response) else{return false};
    response[..n].starts_with(b"HTTP/1.1 200 ")||response[..n].starts_with(b"HTTP/1.0 200 ")
}

pub(super) struct McpBadge {
    state: Arc<AtomicBool>,
    last: bool,
    ready: Arc<AtomicBool>,
    last_ready: bool,
    lease_path: Option<PathBuf>,
}

impl McpBadge {
    /// Enabled only by the local bridge's fixed marker path. Never interpret
    /// a marker as a command, authorization, or a request to act.
    pub(super) fn from_environment() -> Option<Self> {
        let path = PathBuf::from(std::env::var_os("WAI_MCP_STATUS_FILE")?);
        if !path.is_absolute()
            || path.file_name()?.to_str()? != "island-health.json"
            || path.parent()?.file_name()?.to_str()? != "state"
        {
            return None;
        }
        let lease_path = path.parent()?.join("deskdive-control.json");
        let state = Arc::new(AtomicBool::new(false));
        let ready = Arc::new(AtomicBool::new(false));
        let health_path = path.parent()?.join("pulse-tunnel-health.url");
        let ready_weak = Arc::downgrade(&ready);
        let weak = Arc::downgrade(&state);
        thread::Builder::new()
            .name("wai-mcp-badge".into())
            .spawn(move || {
                loop {
                    if weak.strong_count() == 0 {
                        break;
                    }
                    let value = read_recent(&path);
                    let Some(state) = weak.upgrade() else { break };
                    state.store(value, Ordering::Relaxed);
                    if let Some(ready)=ready_weak.upgrade(){ready.store(tunnel_ready(&health_path),Ordering::Relaxed);}
                    drop(state);
                    thread::sleep(PERIOD);
                }
            })
            .ok()?;
        Some(Self {
            state,
            last: false,
            ready, last_ready: false,
            lease_path: Some(lease_path),
        })
    }

    #[cfg(test)]
    pub(super) fn fixture(recent: bool) -> Self {
        Self {
            state: Arc::new(AtomicBool::new(recent)),
            last: recent,
            ready:Arc::new(AtomicBool::new(false)),last_ready:false,
            lease_path: None,
        }
    }

    /// Called after emergency Stop has been dispatched and before a local
    /// restart. Refuse to reuse a previous remote lease. Never follow a link.
    pub(super) fn revoke_old_lease(&self) -> bool {
        let Some(path) = &self.lease_path else {
            return cfg!(test);
        };
        let meta = match std::fs::symlink_metadata(path) {
            Ok(m) => m,
            Err(e) if e.kind() == std::io::ErrorKind::NotFound => return true,
            Err(_) => return false,
        };
        if !meta.is_file() || meta.file_type().is_symlink() {
            return false;
        }
        #[cfg(target_os = "windows")]
        {
            use std::os::windows::fs::MetadataExt;
            if meta.file_attributes() & 0x400 != 0 {
                return false;
            }
        }
        std::fs::write(path, b"{}").is_ok()
    }

    pub(super) fn recent(&self) -> bool {
        self.state.load(Ordering::Relaxed)
    }

    pub(super) fn ready(&self)->bool{self.ready.load(Ordering::Relaxed)}

    pub(super) fn changed(&mut self) -> bool {
        let value = self.recent();
        let ready=self.ready();
        let changed = self.last != value || self.last_ready!=ready;
        self.last = value;self.last_ready=ready;
        changed
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn report_only_recent_actual_request() {
        assert!(recent(br#"{"mcp_seen":100,"version":"3.9.0"}"#, 100));
        assert!(recent(br#"{"mcp_seen":100}"#, 160));
        assert!(!recent(br#"{"mcp_seen":100}"#, 161));
        assert!(!recent(br#"{"mcp_seen":101}"#, 100));
    }

    #[test]
    fn malformed_or_oversize_is_inactive() {
        assert!(!recent(b"", 100));
        assert!(!recent(br#"{"mcp_seen":"100"}"#, 100));
        assert!(!recent(br#"{"mcp_seen":100,"mcp_seen":101}"#, 100));
        assert!(!recent(&vec![b' '; 257], 100));
    }

    #[test]
    fn health_is_only_loopback_host_and_port(){
        assert_eq!(health_port(b"http://127.0.0.1:12345/"),Some(12345));
        for bad in [b"http://evil.test:8080".as_slice(),b"http://127.0.0.1:22/secret",b"http://127.0.0.1:0",b"https://127.0.0.1:1111",b"http://127.0.0.1:1@evil.test"]{assert_eq!(health_port(bad),None);}
    }
    #[test]
    fn badge_changes_only_on_state_transition() {
        let state = Arc::new(AtomicBool::new(false));
        let mut b = McpBadge {
            state: state.clone(),
            last: false,
            ready:Arc::new(AtomicBool::new(false)),last_ready:false,
            lease_path: None,
        };
        assert!(!b.changed());
        state.store(true, Ordering::Relaxed);
        assert!(b.changed());
        assert!(!b.changed());
        state.store(false, Ordering::Relaxed);
        assert!(b.changed());
    }
}
