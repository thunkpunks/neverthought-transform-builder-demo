import json, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"app"))
from builder import generate_record
from governed_admission_adapter import validate_with_governed_admission
def run():
    intake=json.loads((ROOT/"examples/refund_workflow_example.json").read_text())
    r=generate_record(intake)
    result=validate_with_governed_admission(r)
    assert result["final_state"] in ["ACCEPTED_SEED_RECORD","REJECTED","QUARANTINED"]
    assert "DOMAIN_INFORMED ≠ DOMAIN_VALIDATED" in result["display_warning"]
    missing=validate_with_governed_admission(r, Path(tempfile.gettempdir())/"missing_ga_ref")
    assert missing["final_state"]=="REFERENCE_IMPLEMENTATION_MISSING"
    return 3
