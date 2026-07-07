from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run():
    text=(ROOT/"NON_CLAIMS.md").read_text(encoding="utf-8")
    for term in ["certification","compliance","legal authority","domain validation","runtime","Gate","admissibility","receipt","replay","E1","commercial service"]:
        assert term in text
    for tmpl in (ROOT/"app/templates").glob("*.html"):
        t=tmpl.read_text(encoding="utf-8")
        assert "DOMAIN_INFORMED ≠ DOMAIN_VALIDATED" in t
        assert "Not certification" in t
    return 12
