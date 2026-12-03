"""Sixth-stage resource and night/map overlays over the fixed Stage4 checkpoint (no Stage5 experiment).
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
 "screenSHA256": "7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd",
 "rulesSHA256": "7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9",
 "entrySHA256": "8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639",
 "hostSHA256": "70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8",
 "nativeSHA256": "85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881"
}

def digest(value):
    return hashlib.sha256(value if isinstance(value,bytes) else value.encode()).hexdigest()

def build_sources(root,checkout,ui,manifest=None,game=None):
    root,checkout,ui=map(lambda p:Path(p).resolve(),(root,checkout,ui))
    game=Path(game or checkout/'game').resolve()
    fixed=runpy.run_path(str(checkout/"combat/assemble-combat.py"))
    prior=runpy.run_path(str(game/"assemble-game.py"))
    entry,old_meta,old=prior["build_sources"](root,checkout,game)
    if any(old_meta[k]!=v for k,v in BASE.items()):
        raise ValueError("Not the fixed Stage4 production checkpoint")
    plan=json.loads((ui/"manifest.json").read_text()) if manifest is None else manifest
    if plan.get("schema")!=1 or plan.get("base")!=BASE:
        raise ValueError("Incorrect release manifest base")
    if set(old)!=set(("screen","rules","host","native")) or any(digest(old[k])!=BASE[k+"SHA256"] for k in old):
        raise ValueError("Stage4 component hash mismatch")
    if any(entry.count(old[k])!=1 for k in ("screen","rules","host")):
        raise ValueError("Unique embedded Stage4 source block required")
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
    # Package additions are independently new text, never write original roots.
    # Validate each explicit missing subpackage entry and return only metadata.
    added=[]
    original_package=(root/"wechat/game.json").read_bytes()
    if plan.get("packageAdditions") and digest(original_package)!=plan.get("packageBaseSHA256"):
        raise ValueError("Exact original game.json package baseline required")
    package=json.loads(original_package)
    groups=package.get("subpackages",package.get("subPackages",[]))
    roots={str(g["root"]).rstrip("/") for g in groups}
    for item in plan.get("packageAdditions",[]):
        dest=Path(item["path"])
        if dest.is_absolute() or ".." in dest.parts or len(dest.parts)<2 or dest.name!="game.js" or str(dest.parent) not in roots:
            raise ValueError("Only a registered missing subpackage entry may be added")
        if (root/"wechat"/dest).exists() or str(dest) in [x["path"] for x in added]:
            raise ValueError("An existing/duplicate package path may not be replaced")
        _,new_entry=fixed["checked_path"](ui,item["source"],item["sourceSHA256"])
        subprocess.run(["node","--check"],input=new_entry,text=True,capture_output=True,check=True)
        added.append({"path":str(dest),"sourceSHA256":digest(new_entry),"bytes":len(new_entry.encode("utf-8"))})
    result=entry.replace(old["screen"],out["screen"],1).replace(old["rules"],out["rules"],1).replace(old["host"],out["host"],1)
    return result,{
      "screenSHA256":digest(out["screen"]),"rulesSHA256":digest(out["rules"]),
      "entrySHA256":digest(result),"entryBytes":len(result.encode()),
      "hostSHA256":digest(out["host"]),"nativeSHA256":digest(out["native"]),"embeddedMediaChecked":45,"packageAdditions":added,
      "modules":[m["name"] for m in plan["modules"]]+[m["name"] for m in plan.get("links",[])],
      "savedMedia":False},out

def build(root,checkout,ui,manifest=None,game=None):
    entry,meta,_=build_sources(root,checkout,ui,manifest,game)
    return entry,meta

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--base",type=Path,required=True)
    p.add_argument("--checkout",type=Path,required=True)
    p.add_argument("--release",type=Path)
    p.add_argument("--game",type=Path)
    a=p.parse_args()
    _,meta=build(a.base,a.checkout,a.release or a.checkout/"release",game=a.game)
    print(json.dumps(meta,indent=2))
