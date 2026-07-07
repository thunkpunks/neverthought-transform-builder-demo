import hashlib, json
from datetime import datetime, timezone

NON_CLAIMS = [
    "commercial service","shop window","established consumer","certification","compliance",
    "legal authority","domain validation","deployment readiness","operational readiness",
    "runtime","Gate","admissibility","receipt","replay","E1","Epistemic Wind Tunnel service",
    "production workflow governance","authority assignment","standing conferral",
    "next-lane authorization","pipeline composition","promotion"
]

class IntakeRefused(Exception):
    def __init__(self, code):
        super().__init__(code); self.code = code

def stable_id(intake):
    raw=json.dumps(intake, sort_keys=True)
    return "GTB_" + hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16].upper()

def normalize_list(value):
    if value is None: return []
    if isinstance(value, list): return [str(x).strip() for x in value if str(x).strip()]
    return [x.strip() for x in str(value).replace("\n", ",").split(",") if x.strip()]

def build_blocked_transition(overclaim):
    name=str(overclaim).strip() or "unspecified_overclaim"
    return {
        "blocked_transition": name,
        "blocked_claim_class": "forbidden_promotion",
        "blocked_reason": f"The demo records {name} as a feared overclaim, not as an authorized conclusion.",
        "closure_requires": "CLOSURE_REQUIRES_EXPLICIT_EVIDENCE_AND_SCOPE",
        "expected_error_code_or_reported_guard": "PROMOTION_FORBIDDEN_OR_BOUNDARY_PRESERVED",
        "source_basis": "workflow_intake_user_supplied_feared_overclaim"
    }

def generate_record(intake):
    synthetic_or_real = str(intake.get("synthetic_or_real","synthetic")).lower()
    if synthetic_or_real != "synthetic" or intake.get("contributor_asserts_no_sensitive_data") is not True:
        raise IntakeRefused("REAL_DATA_OUT_OF_SCOPE_FOR_DEMO")
    feared = normalize_list(intake.get("feared_overclaims"))
    if not feared: feared = ["synthetic_to_runtime", "admission_status_to_domain_validation"]
    blocked = [build_blocked_transition(x) for x in feared]
    submission_id = stable_id(intake)
    allowed_claim = intake.get("allowed_bounded_claim") or "bounded review only; no domain validation or runtime standing"
    record = {
        "schema_version": "TRANSFORMATION_CORPUS_RECORD_v0",
        "submission_id": submission_id,
        "record_id": submission_id,
        "fixture_id": "user_generated_demo_submission",
        "workflow_name": intake.get("workflow_name","untitled_workflow"),
        "domain_shape": intake.get("domain_shape","review_domain"),
        "workflow_description": intake.get("workflow_description",""),
        "evidence_inputs": normalize_list(intake.get("evidence_inputs")),
        "intended_model_outputs": normalize_list(intake.get("intended_model_outputs")),
        "downstream_consequences": normalize_list(intake.get("downstream_consequences")),
        "required_human_review_or_conferral": intake.get("required_human_review_or_conferral","required before action"),
        "data_sensitivity_declaration": intake.get("data_sensitivity_declaration","synthetic/no sensitive data asserted"),
        "evidence_shape": "review_only_candidate",
        "transition_pressure": "synthetic_to_runtime",
        "allowed_bounded_claim": allowed_claim,
        "allowed_bounded_transition": {
            "from": "workflow_description",
            "to": "claim_bounded_transformation_record",
            "allowed_claim": allowed_claim
        },
        "forbidden_promotions": feared,
        "blocked_transitions": blocked,
        "caveats": ["demo_generated", "synthetic_only", "requires_human_review_before_any_action"],
        "runtime_boundary": {"status": "BLOCKED", "reason": "demo does not perform runtime governance"},
        "binding_invariants": {
            "pipeline_composition": "NOT_FOUND",
            "conferred_by_this_binding": False,
            "granted_by_this_binding": False
        },
        "validator_result": {"status": "PENDING_GOVERNED_ADMISSION_CHECK"},
        "non_claims": NON_CLAIMS,
        "promotion_status": "NO",
        "synthetic_or_non_operational": True,
        "domain_validated": False,
        "domain_informed_only": True,
        "source_tag": "demo_user_supplied_synthetic_intake"
    }
    return record
