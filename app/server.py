from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import json
from builder import generate_record, IntakeRefused
from governed_admission_adapter import validate_with_governed_admission
from packet_export import export_packet

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(open("app/templates/index.html",encoding="utf-8").read().encode("utf-8"))
    def do_POST(self):
        length=int(self.headers.get("Content-Length","0"))
        data=parse_qs(self.rfile.read(length).decode("utf-8"))
        intake={k:v[0] for k,v in data.items()}
        intake["feared_overclaims"]=intake.get("feared_overclaims","").split(",")
        intake["contributor_asserts_no_sensitive_data"]=intake.get("contributor_asserts_no_sensitive_data")=="on"
        try:
            record=generate_record(intake)
            result=validate_with_governed_admission(record)
            packet=export_packet(intake, record, result)
            body=f"<h1>Result: {result.get('final_state')}</h1><p>DOMAIN_INFORMED ≠ DOMAIN_VALIDATED</p><p>Packet: {packet}</p><p>Not certification, compliance, legal authority, domain validation, runtime, Gate, admissibility, receipt, replay, E1, deployment readiness, commercial service, or Epistemic Wind Tunnel service.</p>"
        except IntakeRefused as e:
            body=f"<h1>QUARANTINED</h1><p>{e.code}</p>"
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(body.encode("utf-8"))

def main():
    HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
if __name__=="__main__": main()
