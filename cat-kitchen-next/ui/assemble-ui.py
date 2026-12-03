"""Third-stage new UI/lifecycle overlays over the fixed combat checkpoint.
Only in-memory assembly. Rejects changed base, overlapping edits, or wrong
module hashes; no original project or media is written.
"""
import argparse
import hashlib
import json
import re
import runpy
import subprocess
from pathlib import Path

BASE={
 "screenSHA256":"864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7",
 "rulesSHA256":"a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5",
 "entrySHA256":"e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0",
 "hostSHA256":"81f3540381375d1e7ccd6a4df3be26239ccc44f5587436391093fffca5719b54",
 "nativeSHA256":"c72d2eb23f0e2b1b867b047a487ebab35a612a7e4ac3edc274a59fd11275321a",
}

def digest(value):
    return hashlib.sha256(value if isinstance(value,bytes) else value.encode()).hexdigest()

def build_sources(root,checkout,ui,manifest=None):
    root,checkout,ui=map(lambda p:Path(p).resolve(),(root,checkout,ui))
    fixed=runpy.run_path(str(checkout/"combat/assemble-combat.py"))
    entry,old_meta=fixed["build"](root,checkout,checkout/"combat")
    if any(old_meta[k]!=BASE[k] for k in ("screenSHA256","rulesSHA256","entrySHA256")):
        raise ValueError("Not the fixed seven-module combat checkpoint")
    plan=json.loads((ui/"manifest.json").read_text()) if manifest is None else manifest
    if plan.get("schema")!=1 or plan.get("base")!=BASE:
        raise ValueError("Incorrect UI manifest base")
    old={}
    for kind in ("screen","rules","host"):
        found=[s for s in re.findall(r"<script(?:\s[^>]*)?>(.*?)</script>",entry,re.S) if digest(s)==BASE[kind+"SHA256"]]
        if len(found)!=1 or entry.count(found[0])!=1:
            raise ValueError("Unique source block expected")
        old[kind]=found[0]
    old["native"]=(root/"wechat/game.js").read_bytes().decode("utf-8")
    if digest(old["native"])!=BASE["nativeSHA256"]:
        raise ValueError("Native host source hash changed")
    variants={k:[] for k in old}
    prefixes={k:[] for k in old}
    seen=set()
    for mod in plan["modules"]:
        name,kind=mod["name"],mod["kind"]
        if name in seen or kind not in old:
            raise ValueError("Invalid duplicate/module kind: "+name)
        seen.add(name)
        srcpath,src=fixed["checked_path"](ui,mod["source"],mod["sourceSHA256"])
        adap,_=fixed["checked_path"](ui,mod["adapter"],mod["adapterSHA256"])
        function=mod["function"]
        if not re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]*",function):
            raise ValueError("Invalid adapter function")
        if adap.suffix==".py":
            candidate=runpy.run_path(str(adap))[function](old[kind],src)
        elif adap.suffix==".js":
            node="const fs=require('node:fs'); const f=require(process.argv[1])[process.argv[2]]; process.stdout.write(f(fs.readFileSync(0,'utf8'),fs.readFileSync(process.argv[3],'utf8')))"
            candidate=subprocess.run(["node","-e",node,str(adap),function,str(srcpath)],
                  input=old[kind],text=True,capture_output=True,check=True).stdout
        else:
            raise ValueError("Unknown adapter language")
        prefix=src+"\n"
        mode=mod.get("prefix","source")
        if mode=="source":
            if not candidate.startswith(prefix):raise ValueError("Independent source prefix mismatch: "+name)
            variants[kind].append((name,candidate[len(prefix):]))
            prefixes[kind].append(prefix)
        elif mode=="adapter":
            if candidate==old[kind]:raise ValueError("No change: "+name)
            variants[kind].append((name,candidate))
        else:
            raise ValueError("Unknown adapter prefix")
    out={}
    for kind in old:
        if kind=="host":
            # The host embeds existing media in one very long line. Never run a
            # generic diff over those bytes; allow exactly one initial adapter.
            if len(variants[kind])>1:raise ValueError("Multiple H5 host adapters need an explicit link")
            out[kind]="".join(prefixes[kind])+(variants[kind][0][1] if variants[kind] else old[kind])
        else:
            out[kind]="".join(prefixes[kind])+fixed["merge"](old[kind],variants[kind])
    # Explicit integration adapters may run only on a hashed exact combined target.
    for link in plan.get("links",[]):
        name,kind=link["name"],link["kind"]
        if name in seen or kind not in out or digest(out[kind])!=link["baseSHA256"]:
            raise ValueError("Incorrect integration-link base: "+name)
        seen.add(name)
        _,src=fixed["checked_path"](ui,link["source"],link["sourceSHA256"])
        adap,_=fixed["checked_path"](ui,link["adapter"],link["adapterSHA256"])
        func=link["function"]
        if adap.suffix!=".py" or not re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]*",func):
            raise ValueError("Invalid integration-link adapter")
        adapter=runpy.run_path(str(adap))[func]
        call=link.get("call","source-sha")
        if call=="source-sha":linked=adapter(out[kind],src,link["baseSHA256"])
        elif call=="sha":linked=adapter(out[kind],link["baseSHA256"])
        else:raise ValueError("Invalid integration-link signature")
        mode=link.get("prefix","source")
        if mode=="source" and not linked.startswith(src+"\n"):raise ValueError("Integration link prefix mismatch")
        if mode not in ("source","adapter") or linked==out[kind]:raise ValueError("Invalid integration-link result")
        out[kind]=linked
    for value in out.values():
        subprocess.run(["node","--check"],input=value,text=True,capture_output=True,check=True)
    import re as _re
    media=_re.compile(r"""data:[^;,\s"\']+;base64,[A-Za-z0-9+/=]+""")
    if len(media.findall(old["host"]))!=45 or media.findall(old["host"])!=media.findall(out["host"]):
        raise ValueError("Existing embedded media has changed")
    result=entry.replace(old["screen"],out["screen"],1).replace(old["rules"],out["rules"],1).replace(old["host"],out["host"],1)
    return result,{
      "screenSHA256":digest(out["screen"]),"rulesSHA256":digest(out["rules"]),
      "entrySHA256":digest(result),"entryBytes":len(result.encode()),
      "hostSHA256":digest(out["host"]),"nativeSHA256":digest(out["native"]),"embeddedMediaChecked":45,
      "modules":[m["name"] for m in plan["modules"]]+[m["name"] for m in plan.get("links",[])],
      "savedMedia":False},out

def build(root,checkout,ui,manifest=None):
    entry,meta,_=build_sources(root,checkout,ui,manifest)
    return entry,meta

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--base",type=Path,required=True)
    p.add_argument("--checkout",type=Path,required=True)
    p.add_argument("--ui",type=Path)
    a=p.parse_args()
    _,meta=build(a.base,a.checkout,a.ui or a.checkout/"ui")
    print(json.dumps(meta,indent=2))
