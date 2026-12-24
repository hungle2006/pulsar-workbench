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
    return "Open Pulsar Workbench (0.1.0-preview.3)" in t and "No screen capture or control is granted" in t and "Double-Esc or Stop ends control" in t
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
    d.text((82,642),"Developer preview 0.1.0-preview.3 • no ChatGPT account or real tunnel",font=font(17),fill="#9fb2c9")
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

U.WindowFromPoint.argtypes=[W.POINT]
U.WindowFromPoint.restype=W.HWND
U.GetAncestor.argtypes=[W.HWND,W.UINT]
U.GetAncestor.restype=W.HWND
U.SetCursorPos.argtypes=[C.c_int,C.c_int]
U.SetCursorPos.restype=W.BOOL
U.mouse_event.argtypes=[W.DWORD,W.DWORD,W.DWORD,W.DWORD,C.c_size_t]
def click_exact_native(win,dx,dy):
    assert native(win) and U.IsWindowVisible(win[0]),"Selected window is not the verified native app"
    x0,y0,x1,y1=win[3]
    w=x1-x0;h=y1-y0
    x=x0+int(w*dx);y=y0+int(w*dy)
    assert x0+4<x<x1-4 and y0+4<y<y1-4,"Target outside panel"
    hit=U.WindowFromPoint(W.POINT(x,y))
    assert hit and (hit==win[0] or U.GetAncestor(hit,2)==win[0]),"Target is obscured; no input sent"
    assert U.SetCursorPos(x,y),"Cursor not available"
    time.sleep(0.08)
    assert U.WindowFromPoint(W.POINT(x,y))==hit,"Target changed; no input sent"
    # This mouse click is performed by the test harness in an isolated demo VM.
    # It never authorizes the app to control a desktop or grants a desktop lease.
    U.mouse_event(0x0002,0,0,0,0)
    U.mouse_event(0x0004,0,0,0,0)
    print("Clicked verified Pulsar window at relative",dx,dy)
def wait_match(predicate,seconds=20):
    deadline=time.monotonic()+seconds
    while time.monotonic()<deadline:
        matches=[w for w in windows() if predicate(w)]
        if matches:
            return max(matches,key=lambda w:(w[3][2]-w[3][0])*(w[3][3]-w[3][1]))
        time.sleep(0.15)
    return None
def wait_capture(predicate,seconds=20,strict=False):
    deadline=time.monotonic()+seconds
    last_shapes=None
    while time.monotonic()<deadline:
        matches=[w for w in windows() if predicate(w)]
        matches.sort(key=lambda w:(w[3][2]-w[3][0])*(w[3][3]-w[3][1]),reverse=True)
        shapes=[(w[1],w[3][2]-w[3][0],w[3][3]-w[3][1]) for w in matches]
        if shapes!=last_shapes and shapes:
            print("Waiting for visible app window",shapes)
            last_shapes=shapes
        for win in matches:
            img=capture(win[3],strict=strict)
            if img is not None:
                return win,img
        time.sleep(0.22)
    return None,None
def menu(win):
    if not native(win):return False
    x0,y0,x1,y1=win[3]
    w=x1-x0;h=y1-y0
    return 220<=w<=600 and 110<=h<=500 and 0.4<h/w<1.3
def result_dialog(win):
    if win[1]!="Pulsar Workbench | Local trial":return False
    try:
        p=Path(win[2]).resolve()
        if p.name.lower()!="pulsarengine.exe" or not p.is_relative_to(ROOT.resolve()):return False
    except (OSError,ValueError):return False
    return True
def build():
    raw=subprocess.check_output([sys.executable,"tests/verify_windows_bundle.py",str(ROOT)],text=True,encoding="utf-8",errors="replace",timeout=120)
    receipt=next(json.loads(line) for line in raw.splitlines() if line.startswith('{"compiled_mcp_tools":'))
    trial_json=next(json.loads(line) for line in raw.splitlines() if line.startswith('{"local_trial":'))
    assert receipt["compiled_mcp_tools"]==108 and receipt["system_reads"]==4 and receipt["no_remote_updater"]
    assert trial_json["local_trial"]=="PASS" and trial_json["tools_loaded"]==108
    assert trial_json["network"] is False and trial_json["desktop_input"] is False
    (OUT/"local-mcp-receipt.json").write_text(json.dumps(receipt,indent=2),encoding="utf-8")
    (OUT/"local-trial-ci-receipt.json").write_text(json.dumps(trial_json,indent=2),encoding="utf-8")
    add(card("Try Pulsar in under a minute.","Actual Preview 3 on a clean Windows test machine.",details=[
        "One click for your first local test",
        "Rust native UI • Python MCP • Go launcher",
        "No account, API key or AI model needed",
        "Verified unsigned developer preview from GitHub"]),3)
    backdrop=subprocess.Popen([sys.executable,"-c",
      "import tkinter as t; r=t.Tk();r.title('Pulsar recording backdrop');r.configure(bg='#172033');r.attributes('-fullscreen',True);r.attributes('-topmost',False);r.mainloop()"],
      creationflags=subprocess.CREATE_NO_WINDOW)
    time.sleep(1.0)
    print("Neutral recording background running",backdrop.poll() is None)
    try:
        subprocess.Popen([str(ROOT/"PulsarWorkbench.exe")],cwd=str(ROOT))
        prompt=wait_match(find_prompt,18)
        assert prompt is not None,"Expected exact local-link-only popup unavailable; no confirmation attempted"
        img=capture(prompt[3],strict=True)
        assert img is not None,"Could not capture the actual launch popup"
        img.save(EVIDENCE/"actual-launch-confirmation.png")
        add(card("1. Open Pulsar Workbench.","Approve the local connection only. No desktop control is granted.",img),3.4)
        button=U.GetDlgItem(prompt[0],6)
        assert button,"Confirmation button missing; no acceptance attempted"
        U.PostMessageW(prompt[0],0x0111,6,int(button))
        print("Disposable VM local-link confirmation accepted")
        app,img=wait_capture(menu,25)
        assert app is not None and img is not None,"Could not capture real native main menu; no click attempted"
        img.save(EVIDENCE/"actual-main-menu.png")
        add(card("2. Open Try / Tools.","Find the button in the native Pulsar panel.",img),3.6)
        # Pinned Preview 3 Rust layout: main sheet is nominal 336 LU wide,
        # the right button is centered near x=0.75w and y=28/336w.
        click_exact_native(app,0.75,28/336)
        old_rect=app[3]
        sub,img=wait_capture(lambda w:menu(w) and abs((w[3][2]-w[3][0])-(old_rect[2]-old_rect[0]))<12 and (w[3][3]-w[3][1])>(old_rect[3]-old_rect[1])+16,15)
        assert sub is not None and img is not None,"Tools submenu not visible; no further clicks"
        img.save(EVIDENCE/"actual-try-tools.png")
        add(card("3. Choose Try locally (no account).","The first action reads only the machine's own basic health metrics.",img),4.2)
        # Tools sheet has a 12 LU leading margin, a 36 LU Back row and
        # the 36 LU first trial row centered at 66 LU.
        click_exact_native(sub,0.50,66/336)
        result,img=wait_capture(result_dialog,26,strict=True)
        assert result is not None and img is not None,"The exact native Local trial result did not appear"
        msg="\n".join(children(result[0]))
        assert "Local trial complete!" in msg and "No Internet, account, API key, AI model or desktop control used." in msg
        patterns={
          "tools_loaded":r"MCP tools loaded:\s*(\d+)",
          "cpu_threads":r"CPU threads:\s*(\d+)",
          "ram_available_gib":r"Available RAM:\s*([\d.]+)\s*/",
          "ram_total_gib":r"Available RAM:\s*[\d.]+\s*/\s*([\d.]+)\s*GiB",
          "disk_free_gib":r"Free disk space on install drive:\s*([\d.]+)\s*GiB",
        }
        values={}
        for key,pattern in patterns.items():
            m=re.search(pattern,msg)
            assert m is not None,key
            values[key]=float(m.group(1)) if key.endswith("_gib") else int(m.group(1))
        assert values["tools_loaded"]==108 and values["cpu_threads"]>0 and 0<=values["ram_available_gib"]<=values["ram_total_gib"] and values["disk_free_gib"]>=0
        img.save(EVIDENCE/"actual-local-trial-result.png")
        add(card("4. Your local trial is complete.","Real popup from the released Windows installer on the CI test machine.",img),6.0)
        status={"capture":"actual_native_ui_clickthrough","release":"0.1.0-preview.3","tools_click":True,"local_trial_click":True,
                "result_popup_verified":True,"actual_chatgpt":False,"actual_tunnel":False,"desktop_control_granted":False,
                "displayed_machine_metrics":values,"network":False,"model_calls":False,"screen_capture_by_product":False}
        (OUT/"capture-receipt.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
        print("ACTUAL LOCAL TRIAL",json.dumps(status))
        add(card("Ready for your own private setup?","No network or model calls were required for this beginner trial.",details=[
            "github.com/hungle2006/pulsar-workbench",
            "Later: Pulsar > Connect > your own private Tunnel",
            "Optional ChatGPT integration • local consent and Stop",
            "Unsigned developer preview; review setup notes first"]),3.8)
    finally:
        if backdrop.poll() is None:backdrop.terminate()
if __name__=="__main__":build()
