import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"app"))
from builder import generate_record, IntakeRefused
def run():
    intake=json.loads((ROOT/"examples/refund_workflow_example.json").read_text())
    r=generate_record(intake)
    assert r["runtime_boundary"]["status"]=="BLOCKED"
    assert r["promotion_status"]=="NO"
    assert r["binding_invariants"]["pipeline_composition"]=="NOT_FOUND"
    assert r["binding_invariants"]["conferred_by_this_binding"] is False
    assert r["binding_invariants"]["granted_by_this_binding"] is False
    assert r["blocked_transitions"][0]["closure_requires"]=="CLOSURE_REQUIRES_EXPLICIT_EVIDENCE_AND_SCOPE"
    bad=dict(intake); bad["synthetic_or_real"]="real"
    try: generate_record(bad); raise AssertionError("real data admitted")
    except IntakeRefused as e: assert e.code=="REAL_DATA_OUT_OF_SCOPE_FOR_DEMO"
    return 7
