import csv, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda:f.read(1048576), b""): h.update(c)
    return h.hexdigest().upper()
def role(rel):
    s=str(rel).replace("\\","/")
    if s.startswith("app/"): return "demo_app"
    if s.startswith("schemas/"): return "schema"
    if s.startswith("tests/"): return "test"
    if s.startswith("scripts/"): return "script"
    if s.startswith("reports/"): return "report"
    if s.startswith("examples/"): return "example"
    return "documentation"
rows=[]
for p in sorted(ROOT.rglob("*")):
    if p.is_file() and "__pycache__" not in p.parts and p.name!="SHA256SUMS.csv" and not (p.suffix==".zip" and "demo_runs" in p.parts):
        rel=p.relative_to(ROOT); rows.append({"relative_path":str(rel).replace("\\","/"),"sha256":sha(p),"byte_length":p.stat().st_size,"file_role":role(rel),"status":"BUILT_IN_DEMO_REPO"})
with (ROOT/"SHA256SUMS.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["relative_path","sha256","byte_length","file_role","status"]); w.writeheader(); w.writerows(rows)
