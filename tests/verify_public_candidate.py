"""Synthetic stdio acceptance on cloud. Never starts native Windows controls."""
import asyncio, pathlib, shutil, tempfile, os, sys, json, ast, re
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
async def main():
    with tempfile.TemporaryDirectory() as temp:
        root=pathlib.Path(temp)
        for n in ("server.py","capabilities_v3.py"):
            raw=(pathlib.Path(__file__).resolve().parents[1]/"src"/"bridge"/n).read_text(encoding="utf-8")
            ast.parse(raw)
            assert "Windows AI Agent" not in raw, "Old product title"
            assert not re.search(r"source_maintenance|apply_agent_update|source-updates-v41|--pulse-update-preflight|prj_mWPPq|team_cDwNi|D:\\Downloads|ai-writing-office|hope-1091|tunnel_[a-f0-9]{32}",raw),n
            shutil.copyfile(pathlib.Path(__file__).resolve().parents[1]/"src"/"bridge"/n,root/n)
        env={k:v for k,v in os.environ.items() if not re.search(r'API_KEY|TOKEN|SECRET|PASSWORD|AUTHORIZATION',k,re.I)}
        env.update(LOCALAPPDATA=str(root/"local"),APPDATA=str(root/"appdata"))
        async with asyncio.timeout(20):
          async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(root/"server.py")],env=env)) as (r,w):
            async with ClientSession(r,w) as ses:
                await ses.initialize()
                names={x.name for x in (await ses.list_tools()).tools}
                assert not any("agent_update" in x or "source_read" in x or "vercel_cleanup" in x or "office_web_structure" in x for x in names)
                assert {"system_status","pulse_extension_catalog","background_job_start","background_download_start","deskdive_session_stop","deskdive_control_begin"}<=names
                resp=await ses.call_tool("system_status",{})
                assert not resp.isError
                st=resp.structuredContent or json.loads(resp.content[0].text)
                assert st["source_revision"]=="public-preview-2"
                cat=await ses.call_tool("pulse_extension_catalog",{})
                assert not cat.isError
                obj=cat.structuredContent or json.loads(cat.content[0].text)
                assert len(obj["profiles"])==2 and obj["dynamic_execution"] is False
                print(json.dumps({"tool_count":len(names),"update_tools":0,"personal_office_tools":0,"profiles":len(obj["profiles"]),"status":"PASS","native_binary_run":False}))
if __name__=="__main__":asyncio.run(main())
