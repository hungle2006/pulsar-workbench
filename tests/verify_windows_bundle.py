"""Smoke-test the compiled bundle on disposable Windows CI; no desktop capture/input or external account."""
import asyncio, hashlib, json, os, re, subprocess, sys, uuid
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main(root: Path):
    root = root.resolve()
    engine=root/"PulsarEngine.exe"
    native=root/"runtime"/"native-4.2.2"/"bin"/"pulsar-native.exe"
    tunnel=root/"runtime"/"bin"/"tunnel"/"tunnel-client-runtime.exe"
    for path in (engine,native,tunnel,root/"PulsarWorkbench.exe"):
        assert path.is_file(),path.name
        assert path.open("rb").read(2)==b"MZ",path.name
    assert hashlib.sha256(tunnel.read_bytes()).hexdigest()=="a247a5b2fb67c18ea9633932ef61d001c451e73a49af51aaf164a0b77d24bc72"
    assert not any(p.name in {"server.py","capabilities_v3.py","source_maintenance.py","apply_agent_update.py"} for p in root.rglob("*"))
    subprocess.run([str(native),"--version"],check=True,timeout=10,capture_output=True)
    env={k:v for k,v in os.environ.items() if not re.search(r"API_KEY|TOKEN|SECRET|PASSWORD|AUTHORIZATION",k,re.I)}
    demo_proc=subprocess.run([str(engine),"--local-demo-json"],capture_output=True,timeout=20,env=env,check=True)
    demo=json.loads(demo_proc.stdout)
    assert demo["status"]=="ok" and demo["source_revision"]=="public-preview-3"
    assert demo["cpu_threads"]>0 and demo["ram_total_gib"]>0 and demo["disk_free_gib"]>=0
    assert all(demo[key] is False for key in ("network","desktop_input","screen_capture","model_calls"))
    print(json.dumps({"local_trial":"PASS","tools_loaded":demo["tools_loaded"],"network":False,"desktop_input":False}))
    async with asyncio.timeout(80):
        async with stdio_client(StdioServerParameters(command=str(engine),args=[],env=env)) as (r,w):
            async with ClientSession(r,w) as session:
                await session.initialize()
                names={t.name for t in (await session.list_tools()).tools}
                assert demo["tools_loaded"]==len(names)
                assert not any("agent_update" in t or "source_read" in t or "vercel_cleanup" in t for t in names)
                assert {"system_status","background_job_start","background_job_status","pulse_extension_catalog","deskdive_session_stop"} <= names
                async def call(name,args={}):
                    res=await session.call_tool(name,args)
                    assert not res.isError,name
                    return res.structuredContent or json.loads(res.content[0].text)
                st=await call("system_status")
                assert st["source_revision"]=="public-preview-3"
                cat=await call("pulse_extension_catalog")
                assert len(cat["profiles"])==2 and cat["dynamic_execution"] is False
                tok=uuid.uuid4().hex
                job=await call("background_job_start",{"profile":"pulse_health","request_id":tok})
                while job["state"] not in ("complete","complete_with_issues","failed","cancelled"):
                    job=await call("background_job_status",{"job_id":tok,"after_revision":job["revision"],"wait_ms":1200})
                assert job["state"] in ("complete","complete_with_issues") and job["steps_finished"]==4
                assert not job["desktop_input"]
                print(json.dumps({"compiled_mcp_tools":len(names),"system_reads":4,"status":job["state"],"no_remote_updater":True,"no_actual_tunnel_or_desktop_test":True}))
if __name__=="__main__":
    asyncio.run(main(Path(sys.argv[1])))
