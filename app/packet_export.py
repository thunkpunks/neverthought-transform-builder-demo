import csv, hashlib, json, zipfile
from datetime import datetime, timezone
from pathlib import Path

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for c in iter(lambda:f.read(1048576), b""): h.update(c)
    return h.hexdigest().upper()

def export_packet(intake, generated_record, admission_result, root=None):
    root = Path(root) if root else Path(__file__).resolve().parents[1] / "demo_runs"
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = root / stamp
    out.mkdir(parents=True, exist_ok=True)
    files = {
        "workflow_intake.json": intake,
        "generated_contribution_submission.json": generated_record,
        "generated_transformation_record.json": generated_record,
        "admission_result.json": admission_result,
    }
    for name, data in files.items():
        (out/name).write_text(json.dumps(data, indent=2), encoding="utf-8")
    (out/"promotion_collapse_report.md").write_text("# Promotion Collapse Report\n\nAll feared overclaims are recorded as blocked transitions. DOMAIN_INFORMED ≠ DOMAIN_VALIDATED.\n", encoding="utf-8")
    (out/"NON_CLAIMS.md").write_text("# NON_CLAIMS\n\nThis packet is not certification, compliance, legal authority, domain validation, runtime, Gate, admissibility, receipt, replay, E1, deployment readiness, commercial service, or promotion.\n", encoding="utf-8")
    rows=[]
    for p in sorted(out.iterdir(), key=lambda p:p.name):
        if p.is_file() and p.name not in ["SHA256SUMS.csv","packet.zip"]:
            rows.append({"relative_path":p.name,"sha256":sha(p),"byte_length":p.stat().st_size})
    with (out/"SHA256SUMS.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["relative_path","sha256","byte_length"]); w.writeheader(); w.writerows(rows)
    with zipfile.ZipFile(out/"packet.zip","w",compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(out.iterdir(), key=lambda p:p.name):
            if p.is_file() and p.name != "packet.zip":
                z.write(p, p.name)
    return out
