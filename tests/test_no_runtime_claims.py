import json, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"app"))
from builder import generate_record
from governed_admission_adapter import validate_with_governed_admission
from packet_export import export_packet
def run():
    intake=json.loads((ROOT/"examples/refund_workflow_example.json").read_text())
    record=generate_record(intake); result=validate_with_governed_admission(record)
    packet=export_packet(intake, record, result, Path(tempfile.mkdtemp())/"runs")
    required=["workflow_intake.json","generated_contribution_submission.json","generated_transformation_record.json","admission_result.json","promotion_collapse_report.md","NON_CLAIMS.md","SHA256SUMS.csv","packet.zip"]
    for name in required: assert (packet/name).exists(), name
    rendered=(ROOT/"app/templates/results.html").read_text(encoding="utf-8")
    forbidden=["is certification","is compliance","is domain validation"]
    for phrase in forbidden: assert phrase not in rendered.lower()
    return len(required)+1
