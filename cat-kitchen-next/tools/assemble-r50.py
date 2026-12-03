"""Rebuild the independent H5 development overlay from a lawful local R50.
This script returns text in memory; it never serializes the embedded assets.
"""
import argparse
import difflib
import hashlib
import json
import runpy
import subprocess
from pathlib import Path

def digest(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()

def combine(base, variants):
    """Each variant was independently made against the same exact original.
    Fail closed on overlapping replacements, rather than guessing a merge."""
    original = base.splitlines(keepends=True)
    edits = []
    for label, text in variants:
        lines = text.splitlines(keepends=True)
        for action, start, end, left, right in difflib.SequenceMatcher(
                None, original, lines, autojunk=False).get_opcodes():
            if action == "equal":
                continue
            change = (start, end, lines[left:right], label)
            for a, b, contents, owner in edits:
                overlaps = (max(a,start) < min(b,end) or
                            a == b == start == end or
                            a == b and start <= a < end or
                            start == end and a <= start < b)
                if overlaps:
                    raise ValueError(f"Independent changes overlap: {owner} and {label}")
            edits.append(change)
    result = list(original)
    for start, end, contents, _ in sorted(edits, key=lambda p: (p[0],p[1]), reverse=True):
        result[start:end] = contents
    return "".join(result)

def build(root, checkout, include_tutorial=False, include_scout=False):
    root, checkout = Path(root), Path(checkout)
    old_screen = (root/"wechat/screen.js").read_text()
    old_rules = (root/"wechat/rules.js").read_text()
    entry = (root/"play.html").read_text()
    expected = ("e3c99183b6fd6ec7b10d72ccedab94d2af8b753f13d1fce7d60c4912355dd7f7",
                "6d8fdd2cbc9d9b25bb2496e10ae575e3ed9600f7a313de6b975abe6cf8b0926b",
                "0d5f92738c093e71f282369e6325266796ea01b5f1d0e175ae1df840ab51d722")
    if tuple(map(digest, (old_screen,old_rules,entry))) != expected:
        raise ValueError("Original checkout is not the verified R50 baseline")
    if entry.count(old_rules) != 1 or entry.count(old_screen) != 1:
        raise ValueError("Original entry does not contain the exact sources")
    grounded = (checkout/"src/grounded.js").read_text()
    bridge = runpy.run_path(str(checkout/"tools/assemble-grounded-r50.py"))
    composed = bridge["compose_screen"](old_screen,grounded)
    prefix = grounded + "\n"
    if not composed.startswith(prefix):
        raise ValueError("Grounded source prefix mismatch")
    variants = [("grounded",composed[len(prefix):])]
    if include_tutorial:
        tutorial = (checkout/"tutorial/tutorial-guide.js").read_text()
        hook = runpy.run_path(str(checkout/"tutorial/r50-tutorial-bridge.py"))
        variants.append(("tutorial",hook["adapt_screen"](old_screen)))
        prefix += tutorial + "\n"
    if include_scout:
        scout = (checkout/"scout/scout-trace.js").read_text()
        hook = runpy.run_path(str(checkout/"scout/r50-scout-bridge.py"))
        scout_version = hook["compose_screen"](old_screen,scout)
        scout_prefix = scout + "\n"
        if not scout_version.startswith(scout_prefix):
            raise ValueError("Scout source prefix mismatch")
        variants.append(("scout",scout_version[len(scout_prefix):]))
        prefix += scout_prefix
    new_screen = prefix + combine(old_screen,variants)
    aid = checkout/"aid"
    new_rules = subprocess.run(
        ["node","-e","const fs=require('node:fs'),a=require(process.argv[1]);"
         "process.stdout.write(a.applyR50(fs.readFileSync(process.argv[2],'utf8'),"
         "fs.readFileSync(process.argv[3],'utf8')))",
         str((aid/"r50-aid-adapter.js").resolve()),
         str((root/"wechat/rules.js").resolve()),
         str((aid/"aid-priority.js").resolve())],
        check=True,capture_output=True,text=True).stdout
    for name, code in (("screen",new_screen),("rules",new_rules)):
        subprocess.run(["node","--check"],input=code,check=True,
                       text=True,capture_output=True)
    html = entry.replace(old_screen,new_screen,1).replace(old_rules,new_rules,1)
    return html, {"screenSHA256":digest(new_screen),"rulesSHA256":digest(new_rules),
                  "entrySHA256":digest(html),"entryBytes":len(html.encode()),
                  "tutorial":include_tutorial,"scout":include_scout,"savedMedia":False}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base",required=True,type=Path)
    parser.add_argument("--checkout",required=True,type=Path)
    parser.add_argument("--tutorial",action="store_true")
    parser.add_argument("--scout",action="store_true")
    options = parser.parse_args()
    _, metadata = build(options.base,options.checkout,options.tutorial,options.scout)
    print(json.dumps(metadata,indent=2))
