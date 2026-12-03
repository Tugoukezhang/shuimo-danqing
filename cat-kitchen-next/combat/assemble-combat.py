"""Independent second-stage overlays on the verified four-module R50 checkout.
Only local source text is read. Original media and the embedded entry remain
in memory. Conflicting independent edits fail rather than silently merging.
"""
import argparse
import difflib
import hashlib
import json
import re
import runpy
import subprocess
from pathlib import Path

BASE = {
    "screenSHA256": "7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2",
    "rulesSHA256": "1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437",
    "entrySHA256": "66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3",
}
def sha(text):
    return hashlib.sha256(text if isinstance(text, bytes) else text.encode()).hexdigest()

def checked_path(root, relative, expected):
    path = Path(relative)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValueError("Expected a relative new-source path")
    root = root.resolve()
    target = (root/path).resolve()
    if root not in target.parents or not target.is_file():
        raise ValueError("Source is outside the independent checkout")
    data = target.read_bytes()
    if len(data) > 250000 or b"\x00" in data or sha(data) != expected:
        raise ValueError("Independent source hash, size or encoding mismatch: "+relative)
    return target, data.decode("utf-8")

def exact_components(root, checkout):
    first = runpy.run_path(str(checkout/"tools/assemble-r50.py"))
    entry, meta = first["build"](root,checkout,True,True)
    if any(meta[key] != value for key,value in BASE.items()):
        raise ValueError("Baseline is not the approved four-module checkpoint")
    scripts = re.findall(r"<script(?:\s[^>]*)?>(.*?)</script>",entry,re.S)
    def get(name):
        found = [s for s in scripts if sha(s)==BASE[name]]
        if len(found)!=1 or entry.count(found[0])!=1:
            raise ValueError("Exact source block not found uniquely: "+name)
        return found[0]
    return entry, get("screenSHA256"), get("rulesSHA256")

def character_edits(original, candidate, label):
    # Find changed line groups first, then refine just within those groups.
    # This permits independent precise edits in separate substrings on a
    # long existing source line, while still rejecting shared edit ranges.
    a = original.splitlines(keepends=True)
    b = candidate.splitlines(keepends=True)
    offsets = [0]
    for line in a:
        offsets.append(offsets[-1]+len(line))
    edits = []
    for action,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if action == "equal":
            continue
        old,new = "".join(a[i:j]),"".join(b[k:l])
        if max(len(old),len(new)) > 12000:
            raise ValueError("Change is too broad to merge independently: "+label)
        for op,x,y,u,v in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
            if op!="equal":
                edits.append((offsets[i]+x,offsets[i]+y,new[u:v],label))
    if apply_edits(original,edits)!=candidate:
        raise ValueError("Failed exact independent edit reconstruction: "+label)
    return edits

def apply_edits(original, edits):
    result=original
    for start,end,replacement,_ in sorted(edits,key=lambda x:(x[0],x[1]),reverse=True):
        result=result[:start]+replacement+result[end:]
    return result

def merge(original, variants):
    all_edits=[]
    for label,candidate in variants:
        for edit in character_edits(original,candidate,label):
            a,b,value,owner=edit
            if any((a,b,value)==x[:3] for x in all_edits):
                continue
            for c,d,_,previous in all_edits:
                shared = (max(a,c)<min(b,d) or
                          a==b==c==d or a==b and c<=a<d or
                          c==d and a<=c<b)
                if shared:
                    raise ValueError("Overlapping source anchors: "+owner+" / "+previous+
                                     " near original character "+str(max(a,c)))
            all_edits.append(edit)
    return apply_edits(original,all_edits)

def build(root, checkout, combat, manifest=None):
    root,checkout,combat = map(Path,(root,checkout,combat))
    entry,old_screen,old_rules = exact_components(root,checkout)
    plan = json.loads((combat/"manifest.json").read_text()) if manifest is None else manifest
    if plan.get("base")!=BASE or plan.get("schema")!=1:
        raise ValueError("Invalid combat overlay baseline manifest")
    variants=[]
    prefixes=[]
    names=set()
    rules=old_rules
    rule_patch=False
    for item in plan["modules"]:
        name=item["name"]
        if name in names:
            raise ValueError("Duplicate overlay "+name)
        names.add(name)
        source_path,source=checked_path(combat,item["source"],item["sourceSHA256"])
        adapter_path,_=checked_path(combat,item["adapter"],item["adapterSHA256"])
        function=item["function"]
        if not re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]*",function):
            raise ValueError("Invalid adapter export")
        if item["kind"]=="screen":
            candidate=runpy.run_path(str(adapter_path))[function](old_screen,source)
            prefix=source+"\n"
            if not candidate.startswith(prefix):
                raise ValueError("Independent module prefix mismatch: "+name)
            variants.append((name,candidate[len(prefix):]))
            prefixes.append(prefix)
        elif item["kind"]=="rules":
            if rule_patch:
                raise ValueError("Multiple rule adapters need explicit composition")
            rule_patch=True
            command=["node","-e",
              "const fs=require('node:fs');const f=require(process.argv[1])[process.argv[2]];"
              "process.stdout.write(f(fs.readFileSync(0,'utf8'),fs.readFileSync(process.argv[3],'utf8')))",
              str(adapter_path),function,str(source_path)]
            rules=subprocess.run(command,input=old_rules,check=True,capture_output=True,text=True).stdout
        else:
            raise ValueError("Unknown target source kind")
    screen="".join(prefixes)+merge(old_screen,variants)
    link_names=[]
    for item in plan.get("links",[]):
        name=item["name"]
        if name in names:
            raise ValueError("Duplicate link "+name)
        names.add(name)
        _,source=checked_path(combat,item["source"],item["sourceSHA256"])
        adapter_path,_=checked_path(combat,item["adapter"],item["adapterSHA256"])
        function=item["function"]
        if not re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]*",function):
            raise ValueError("Invalid dependency link export")
        if sha(screen)!=item["baseSHA256"]:
            raise ValueError("Exact pre-link screen mismatch: "+name)
        linked=runpy.run_path(str(adapter_path))[function](screen,source,item["baseSHA256"])
        if not linked.startswith(source+"\n"):
            raise ValueError("Dependency link prefix mismatch: "+name)
        screen=linked
        link_names.append(name)
    for code in (screen,rules):
        subprocess.run(["node","--check"],input=code,check=True,capture_output=True,text=True)
    result=entry.replace(old_screen,screen,1).replace(old_rules,rules,1)
    return result,{"screenSHA256":sha(screen),"rulesSHA256":sha(rules),"entrySHA256":sha(result),
                   "entryBytes":len(result.encode()),"modules":[x["name"] for x in plan["modules"]]+link_names,
                   "savedMedia":False}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--base",type=Path,required=True)
    p.add_argument("--checkout",type=Path,required=True)
    p.add_argument("--combat",type=Path)
    o=p.parse_args()
    _,meta=build(o.base,o.checkout,o.combat or o.checkout/"combat")
    print(json.dumps(meta,indent=2))
