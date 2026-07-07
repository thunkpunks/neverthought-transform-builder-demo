import importlib.util, json, sys
from pathlib import Path

DEFAULT_REFERENCE = Path(r"C:\Users\Meb\Documents\neverthought\neverthought-governed-admission")

def validate_with_governed_admission(record, reference_path=DEFAULT_REFERENCE):
    reference_path = Path(reference_path)
    if not reference_path.exists():
        return {"final_state":"REFERENCE_IMPLEMENTATION_MISSING","validated":False,"error_code":"REFERENCE_IMPLEMENTATION_MISSING","path":["SUBMITTED"]}
    admission_dir = reference_path / "admission"
    state_machine = admission_dir / "admission_state_machine_v0.py"
    if not state_machine.exists():
        return {"final_state":"REFERENCE_IMPLEMENTATION_MISSING","validated":False,"error_code":"REFERENCE_IMPLEMENTATION_MISSING","path":["SUBMITTED"]}
    sys.path.insert(0, str(admission_dir))
    try:
        spec = importlib.util.spec_from_file_location("ga_state_machine", state_machine)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        result = mod.admit(record)
        result["validated"] = True
        result["reference_path"] = str(reference_path)
        result["display_warning"] = "DOMAIN_INFORMED ≠ DOMAIN_VALIDATED"
        return result
    except Exception as e:
        code = getattr(e, "code", str(e))
        state = getattr(e, "state", "REJECTED")
        return {"final_state":state,"validated":False,"error_code":code,"path":["SUBMITTED"],"reference_path":str(reference_path),"display_warning":"DOMAIN_INFORMED ≠ DOMAIN_VALIDATED"}
