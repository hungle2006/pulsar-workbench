"""Record installed build dependency versions and license materials without secrets."""
from importlib import metadata
from pathlib import Path
import sys, shutil, json
destination=Path(sys.argv[1]);destination.mkdir(parents=True,exist_ok=True)
report=[]
for dist in metadata.distributions():
    name=dist.metadata.get("Name","").lower()
    if not name:continue
    row={"name":name,"version":dist.version,"license":dist.metadata.get("License-Expression") or dist.metadata.get("License") or "See upstream package notices"}
    report.append(row)
    for path in dist.files or []:
        p=Path(str(path))
        if ".." in p.parts or not any(x.lower().endswith(".dist-info") for x in p.parts):continue
        if not any(x.upper().startswith(("LICENSE","COPYING","NOTICE","COPYRIGHT")) for x in p.parts):continue
        origin=dist.locate_file(path)
        if not Path(origin).is_file():continue
        output=destination/name/p.name
        output.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(origin,output)
(destination/"dependencies.json").write_text(json.dumps(sorted(report,key=lambda x:x["name"]),indent=2),encoding="utf-8")
