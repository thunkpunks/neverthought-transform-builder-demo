import importlib.util, json, sys, traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
tests=sorted((ROOT/"tests").glob("test_*.py"))
total=passed=failed=0; details=[]
for t in tests:
    try:
        spec=importlib.util.spec_from_file_location(t.stem,t); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        n=mod.run(); total+=n; passed+=n; details.append({"file":str(t.relative_to(ROOT)),"status":"PASS","count":n})
    except Exception as e:
        total+=1; failed+=1; details.append({"file":str(t.relative_to(ROOT)),"status":"FAIL","error":str(e),"traceback":traceback.format_exc()})
result={"final_status":"PASS" if failed==0 else "FAIL","demo_tests_total":total,"demo_tests_passed":passed,"demo_tests_failed":failed,"details":details}
print(json.dumps(result,indent=2)); sys.exit(0 if failed==0 else 1)
