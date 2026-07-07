import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
from builder import generate_record
from governed_admission_adapter import validate_with_governed_admission
from packet_export import export_packet
intake=json.loads((Path(__file__).resolve().parents[1]/"examples/refund_workflow_example.json").read_text(encoding="utf-8"))
record=generate_record(intake)
result=validate_with_governed_admission(record)
packet=export_packet(intake, record, result)
print({"final_state":result.get("final_state"),"packet":str(packet)})
