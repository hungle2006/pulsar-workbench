"""Record a disposable Windows CI preview. No real account, tunnel, or desktop-control approval."""
import ctypes as C
from ctypes import wintypes as W
from pathlib import Path
import json, os, re, subprocess, sys, time
from PIL import Image, ImageDraw, ImageFont, ImageGrab
from PIL import ImageStat
OUT = Path("demo-output")
OUT.mkdir(exist_ok=True)
EVIDENCE = OUT/"evidence"
EVIDENCE.mkdir(exist_ok=True)
FRAMES = Path("demo-frames")
FRAMES.mkdir(exist_ok=True)
ROOT = Path(os.environ["LOCALAPPDATA"])/"PulsarWorkbench"
FPS = 5
U = C.WinDLL("user32",use_last_error=True)
K = C.WinDLL("kernel32",use_last_error=True)
DWM = C.WinDLL("dwmapi",use_last_error=True)
DWM.DwmGetWindowAttribute.argtypes=[W.HWND,W.DWORD,C.c_void_p,W.DWORD]
DWM.DwmGetWindowAttribute.restype=C.c_long
try: U.SetProcessDPIAware()
except Exception: pass
EnumProc = C.WINFUNCTYPE(W.BOOL,W.HWND,W.LPARAM)
U.EnumWindows.argtypes=[EnumProc,W.LPARAM]
U.EnumChildWindows.argtypes=[W.HWND,EnumProc,W.LPARAM]
U.GetWindowTextLengthW.argtypes=[W.HWND]
U.GetWindowTextW.argtypes=[W.HWND,W.LPWSTR,C.c_int]
U.GetWindowRect.argtypes=[W.HWND,C.POINTER(W.RECT)]
U.GetWindowThreadProcessId.argtypes=[W.HWND,C.POINTER(W.DWORD)]
U.IsWindowVisible.argtypes=[W.HWND]
U.GetDlgItem.argtypes=[W.HWND,C.c_int]
U.GetDlgItem.restype=W.HWND
U.PostMessageW.argtypes=[W.HWND,W.UINT,W.WPARAM,W.LPARAM]
K.OpenProcess.argtypes=[W.DWORD,W.BOOL,W.DWORD]
K.OpenProcess.restype=W.HANDLE
K.QueryFullProcessImageNameW.argtypes=[W.HANDLE,W.DWORD,W.LPWSTR,C.POINTER(W.DWORD)]
K.CloseHandle.argtypes=[W.HANDLE]
def title(hwnd):
    buf=C.create_unicode_buffer(U.GetWindowTextLengthW(hwnd)+1)
    U.GetWindowTextW(hwnd,buf,len(buf))
    return buf.value
def exe(hwnd):
    pid=W.DWORD()
    U.GetWindowThreadProcessId(hwnd,C.byref(pid))
    handle=K.OpenProcess(0x1000,False,pid.value)
    if not handle: return ""
    try:
        n=W.DWORD(32768)
        b=C.create_unicode_buffer(n.value)
        if K.QueryFullProcessImageNameW(handle,0,b,C.byref(n)): return b.value
        return ""
    finally: K.CloseHandle(handle)
def children(hwnd):
    found=[]
    @EnumProc
    def cb(h,_):
        found.append(title(h));return True
    U.EnumChildWindows(hwnd,cb,0)
    return found
def windows():
    found=[]
    @EnumProc
    def cb(h,_):
        if U.IsWindowVisible(h):
            r=W.RECT()
            if U.GetWindowRect(h,C.byref(r)):
                # The extended visible frame omits invisible resize borders and the
                # drop shadow, so the screenshot is confined to the app window.
                bounds=W.RECT()
                if DWM.DwmGetWindowAttribute(h,9,C.byref(bounds),C.sizeof(bounds))==0 and bounds.right>bounds.left and bounds.bottom>bounds.top:
                    r=bounds
                w,hgt=r.right-r.left,r.bottom-r.top
                if 70<=w<=1500 and 30<=hgt<=1000:
                    found.append((h,title(h),exe(h),(r.left,r.top,r.right,r.bottom)))
        return True
    U.EnumWindows(cb,0)
    return found
def capture(rect,strict=False):
    try:
        img=ImageGrab.grab(bbox=rect,include_layered_windows=True,all_screens=True).convert("RGB")
        if strict and img.width>16 and img.height>16:
            img=img.crop((2,2,img.width-2,img.height-2))
        stats=ImageStat.Stat(img)
        if max(stats.stddev)<9 or img.width<60: return None
        return img
    except Exception as e:
        print("Capture not available:",type(e).__name__)
        return None
def native(win):
    try:
        p=Path(win[2]).resolve()
        return p.name.lower()=="pulsar-native.exe" and p.is_relative_to(ROOT.resolve())
    except (OSError,ValueError): return False
def find_prompt(win):
    if win[1]!="Pulsar Workbench" or Path(win[2]).name.lower() not in {"powershell.exe","pwsh.exe","wscript.exe"}: return False
    t="\n".join(children(win[0]))
    return "Open Pulsar Workbench (0.1.0-preview.2)" in t and "No screen capture or control is granted" in t and "Double-Esc or Stop ends control" in t
def font(n,b=False):
    return ImageFont.truetype(str(Path(os.environ["WINDIR"])/"Fonts"/("segoeuib.ttf" if b else "segoeui.ttf")),n)
def card(title_line,subtitle,image=None,details=None,source="WINDOWS PREVIEW • ACTUAL LOCAL CI"):
    im=Image.new("RGB",(1280,720),"#111827")
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((50,40,1230,680),radius=24,fill="#172033",outline="#324158",width=2)
    d.text((82,64),"PULSAR WORKBENCH",font=font(22,True),fill="#e58fb8")
    d.text((1190,67),source,font=font(17),fill="#9fb2c9",anchor="ra")
    d.text((82,112),title_line,font=font(39,True),fill="#f1f5fa")
    d.text((82,171),subtitle,font=font(20),fill="#b9c7d8")
    if image is not None:
        k=min(1050/image.width,385/image.height,2.6)
        img=image.resize((max(1,int(image.width*k)),max(1,int(image.height*k))),Image.Resampling.LANCZOS)
        x=(1280-img.width)//2;y=227+(385-img.height)//2
        d.rounded_rectangle((x-2,y-2,x+img.width+2,y+img.height+2),radius=4,fill="#324158")
        im.paste(img,(x,y))
    if details:
        for i,line in enumerate(details):
            d.text((100,250+50*i),line,font=font(24,i==0),fill=("#91e9bf" if i==0 else "#e7edf5"))
    d.text((82,642),"Developer preview 0.1.0-preview.2 • no ChatGPT account or real tunnel",font=font(17),fill="#9fb2c9")
    return im
n=0
def add(im,seconds=1/FPS):
    global n
    for _ in range(max(1,round(seconds*FPS))):
        im.save(FRAMES/f"{n:04d}.png")
        n+=1
def result_card(receipt):
    return card("108 MCP tools. One local workspace.","Actual compiled engine response from the clean Windows VM.",details=[
      f'{receipt["compiled_mcp_tools"]} MCP tools registered',
      f'{receipt["system_reads"]} read-only health steps completed',
      f'Status: {receipt["status"]} (no tunnel configured)',
      'No remote updater • no desktop input',
      'No ChatGPT or live private-tunnel test performed'])
def build_live():
    raw=subprocess.check_output([sys.executable,"tests/verify_windows_bundle.py",str(ROOT)],text=True,encoding="utf-8",errors="replace",timeout=120)
    receipt=next(json.loads(line) for line in raw.splitlines() if line.startswith('{"compiled_mcp_tools":'))
    assert receipt["compiled_mcp_tools"]==108 and receipt["system_reads"]==4 and receipt["no_remote_updater"]
    print("DEMO MCP RECEIPT",json.dumps(receipt))
    (OUT/"local-mcp-receipt.json").write_text(json.dumps(receipt,indent=2),encoding="utf-8")
    add(card("Your AI workbench, locally.","Verified installer from GitHub Releases.",details=[
      "SHA-256 verified • Windows x64 • per-user installation",
      "Rust native engine + Python MCP + Go launcher",
      "Open source Apache-2.0 • unsigned developer preview"]),2.8)
    # A neutral temporary backdrop on the isolated recording VM prevents
    # the CI runner console from appearing in the transparent window corners.
    # This is not an overlay replacing the Pulsar UI, and never touches the user PC.
    backdrop=subprocess.Popen([sys.executable,"-c",
      "import tkinter as t; r=t.Tk();r.title('Pulsar recording backdrop');r.configure(bg='#172033');r.attributes('-fullscreen',True);r.attributes('-topmost',False);r.mainloop()"],
      creationflags=subprocess.CREATE_NO_WINDOW)
    time.sleep(1.0)
    print("Neutral recording background running",backdrop.poll() is None)
    subprocess.Popen([str(ROOT/"PulsarWorkbench.exe")],cwd=str(ROOT))
    prompt_ok=False
    panel_count=0
    popup_count=0
    latest=None
    start=time.monotonic()
    while time.monotonic()-start<35:
        wins=windows()
        prompt=next((w for w in wins if not prompt_ok and find_prompt(w)),None)
        if prompt:
            image=capture(prompt[3],strict=True)
            if image is not None:
                popup_count+=1
                if popup_count==1:
                    image.save(EVIDENCE/"actual-local-launch-confirmation.png")
                    add(card("The owner stays in control.","Actual launch confirmation: local link only; no desktop control.",image),1.8)
                if popup_count>=2:
                    button=U.GetDlgItem(prompt[0],6)
                    if button:
                        # Only the exact no-control link prompt on the disposable test VM.
                        # This is not a desktop-control authorization or a consent bypass.
                        U.PostMessageW(prompt[0],0x0111,6,int(button))
                        print("Disposable local-link confirmation clicked")
                        prompt_ok=True
        candidates=[w for w in wins if native(w)]
        for win in candidates:
            img=capture(win[3])
            if img is None: continue
            if panel_count==0:
                img.save(EVIDENCE/"actual-native-panel.png")
            latest=card("The native Windows panel.","Actual Pulsar native window on the disposable Windows VM.",img)
            add(latest);panel_count+=1
            break
        if panel_count>=35: break
        time.sleep(0.20)
    if backdrop.poll() is None: backdrop.terminate()
    print("UI_CAPTURE panel_frames",panel_count,"prompt_frames",popup_count)
    if panel_count:
        add(latest,1.4)
        add(result_card(receipt),4)
        add(card("Try the public preview.","Read the release notes and setup instructions before installing.",details=[
           "github.com/hungle2006/pulsar-workbench",
           "One installer • own private MCP connection",
           "Local permission and Stop • no remote updater"]),3)
    status={"capture":"actual_native_window" if panel_count else "no_native_window_capture",
            "panel_frames":panel_count,"popup_frames":popup_count,
            "local_link_confirmed_on_disposable_ci":prompt_ok,
            "actual_chatgpt":False,"actual_tunnel":False,"desktop_control_granted":False}
    (OUT/"capture-receipt.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
    print(json.dumps(status))
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a") as f:
            f.write("native_panel_captured="+("true" if panel_count else "false")+"\n")
def build_rendered():
    # This is a fallback, not a claimed screen recording. All UI frames are
    # emitted by actual pinned Rust renderer tests, not hand-recreated mockups.
    global n
    for p in FRAMES.glob("*.png"): p.unlink()
    n=0
    receipt=json.loads((OUT/"local-mcp-receipt.json").read_text())
    status=json.loads((OUT/"capture-receipt.json").read_text())
    add(card("Pulsar Workbench — preview","Actual Windows installation and local MCP smoke test.",details=[
        "Rust native UI • Python MCP • Go launcher",
        "Hosted Windows runner could not capture the native desktop",
        "Next scenes: real Rust renderer test fixtures, not screen recording"],source="RENDERED WALKTHROUGH"),3.5)
    directory=Path(os.environ["PULSE_PREVIEW_DIR"])
    for filename,heading,desc in [
        ("pulse-collapsed.png","Compact native panel","Real native Rust renderer fixture • Vietnamese UI"),
        ("pulse-expanded.png","Expanded controls","Real native Rust renderer fixture • no actual desktop control"),
        ("pulse-connection.png","Private connection","Real native Rust renderer fixture • own credentials required"),
        ("pulse-tools.png","Local tools","Real native Rust renderer fixture • approved actions only")]:
        image=Image.open(directory/filename).convert("RGBA")
        bg=Image.new("RGB",image.size,"#202c3e")
        bg.paste(image,mask=image.getchannel("A"))
        bg.save(EVIDENCE/("renderer-"+filename))
        add(card(heading,desc,bg,source="RENDERED WALKTHROUGH"),3.2)
    add(result_card(receipt),4)
    add(card("Try the public preview.","Release notes and instructions on GitHub.",details=[
        "github.com/hungle2006/pulsar-workbench",
        "No real ChatGPT tunnel or desktop-control test claimed"],source="RENDERED WALKTHROUGH"),3)
    status["capture"]="native_renderer_walkthrough_not_screen_recording"
    (OUT/"capture-receipt.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
if __name__=="__main__":
    if "--rendered" in sys.argv: build_rendered()
    else: build_live()
