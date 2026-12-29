"""Render a selection view from the pinned guide, not a new rule source."""
import argparse,hashlib,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REVISION="475901a007e6192cb3da7c640dc73667ed432da6"
SOURCE="Accessible_documentation_design.md"
PIN="ee482bfecd2c7b93b39fb446a51f9e71921aab65741d24c8ddaf17bd83b590ad"
OUTPUT="Document_Accessibility_Rule_Descriptions.md"
def anchor(s):return re.sub(r"[^\w -]","",s.lower()).replace(" ","-")
def cell(s):return " ".join(s.split()).replace("|",r"\|")
def render(root=ROOT):
    data=(root/SOURCE).read_bytes()
    if hashlib.sha256(data).hexdigest()!=PIN:raise ValueError("Guide changed; review rule scope and update source revision and pin")
    text=data.decode();groups={};ids=set()
    for m in re.finditer(r"^## (\d+) (.+)$|^### ([A-Z]+\d\d) (.+)\n\n\*\*(.+?)\*\* ([^\n]+)",text,re.M):
        if m[1]:
            group=m[1]+" "+m[2]
            if m[1]!="12":groups[group]=[]
            continue
        id=m[3]
        if id in ids:raise ValueError(f"Duplicate rule ID {id}")
        ids.add(id)
        # Opening sentence only; full paragraph/scope/exception remains in source.
        opening=re.split(r"(?<=\.)\s+(?=[A-Z])",m[6],maxsplit=1)[0]
        groups[group].append((id,m[4],m[5],opening,text.count("\n",0,m.start())+1))
    expected=set(re.findall(r"^### ([A-Z]+\d\d) ",text,re.M))
    if ids!=expected or not ids:raise ValueError("Rule header/scope inventory mismatch")
    agent=(root/"AGENTS.md").read_text()
    if not all(re.search(r"\b"+id+r"\b",agent) for id in ids):raise ValueError("Rule absent from AGENTS")
    out=["# Document accessibility rule descriptions","",f"**{len(ids)} guide rules · Source snapshot:** `{REVISION}` · editorial selection view, not a new requirement or independent ingestion source.","",
    "Use the [full design guide](Accessible_documentation_design.md) and [agent instructions](AGENTS.md) to determine exact conditions, obligations, evidence and exceptions. The selection text is the opening source sentence, not the entire rule. MUST/SHOULD describe guide policy only when locally adopted and applicable. Preserve the guide's stated reconstruction and eleven unavailable historical attachments; SOURCE attribution is not renewed verification.",
    "", "For each rule, select a suitable method and record evidence for the delivered edition: use [QA02 release checks](Accessible_documentation_design.md#qa02-apply-the-release-checks) and QA01/QA03. Technical inspection, human review, physical proof and reader evaluation answer different questions; no test results are supplied. The scope column is from the main guide, not a reconciliation or change to AGENTS wording.","","## Contents",""]
    out += [f"- [{g}](#{anchor(g)}) ({len(items)})" for g,items in groups.items()]
    for g,items in groups.items():
        out += ["",f"## {g}","","| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |","| --- | --- | --- | --- |"]
        for id,title,scope,opening,line in items:
            url=f"https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/{REVISION}/{SOURCE}?plain=1#L{line}"
            out.append(f"| [{id}]({url}) | {cell(title)} | {cell(scope)} | {cell(opening)} |")
    out += ["","## Maintenance","","Run `python scripts/render_document_rule_descriptions.py --check`. If the guide changes, review its source context and update the revision and pin before regenerating. Do not add this view to the export allowlist. Preserve original scopes, authority and IDs."]
    return "\n".join(out)+"\n"
def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args();target=ROOT/OUTPUT;out=render()
    if a.check:
        if target.read_text()!=out:raise SystemExit("Stale rule descriptions")
        print("Rule descriptions match source.")
    else:target.write_text(out)
if __name__=="__main__":main()
