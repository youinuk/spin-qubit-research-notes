"""Build D-3 through D-7 educational outputs in isolated directories, then check or publish explicit files."""
from pathlib import Path
import argparse
import hashlib
import json
import platform
import shutil
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET
import numpy as np
import matplotlib

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "valley-inference"
EXPECTED = {
    "d3": ["D3-01_landscape_symmetries.svg","D3-02_dynamics_comparison.svg","D3-03_folded_candidates.svg"],
    "d4": ["D4-01_gp_prior.svg","D4-02_conditioning.svg","D4-03_innovations.svg"],
    "d5": ["D5-01_profile_landscape.svg","D5-02_energy_comparison.svg"],
    "d6": ["D6-01_beam_budget.svg","D6-02_sign_paths.svg"],
    "d7": ["D7-01_mode_mass.svg","D7-02_boundary_mass.svg"],
}
MAIN = {"d3":"D3_global_symmetry.py","d4":"D4_gaussian_process.py","d5":"D5_inverse_problem_map.py","d6":"D6_beam_search.py","d7":"D7_constrained_laplace.py"}
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def execute(args, cwd):
    r=subprocess.run([sys.executable,*args],cwd=cwd,check=True,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    print(r.stdout,end="")
    return r.stdout
def verify(write=False, units=None):
    for unit in (units or EXPECTED):
        base=VAL/"code"/unit
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)
            data=work/"outputs"
            data.mkdir()
            stdout=execute([MAIN[unit],"--output-dir",str(data)],base)
            tests=execute(["-m","unittest","discover","-s","tests","-v"],base)
            (data/"stdout.txt").write_text(stdout,encoding="utf-8")
            (data/"tests.txt").write_text(tests,encoding="utf-8")
            for dest in ("first","second"):
                execute(["generate_figures.py","--output-dir",str(work/dest)],base)
            hashes={}
            for name in EXPECTED[unit]:
                p=work/"first"/name
                ET.parse(p)
                hashes[name]=digest(p)
                if hashes[name]!=digest(work/"second"/name):
                    raise AssertionError("nonreproducible SVG: "+name)
            result={"python":platform.python_version(),"numpy":np.__version__,"matplotlib":matplotlib.__version__,
                    "svg_sha256":hashes,"svg_xml_pass":True,"regeneration_match":True,"tests_passed":int(__import__("re").search(r"Ran (\d+) tests?", tests).group(1))}
            if unit=="d3":
                import csv
                rows=list(csv.DictReader((data/"D3_probabilities.csv").open()))
                q=np.array([float(r["Qv"]) for r in rows]).reshape(4,4)
                archived=np.array([[3.110054883511121e-7,3.110054883511078e-7,3.110054883554216e-7,1.1377007679484253e-7],
                                  [6.816679173189394e-5,6.816679173189396e-5,6.816679173182146e-5,7.916908490224672e-5],
                                  [.0025042463308705154,.002504246330870512,.002504246330870565,.001741542361167587],
                                  [.03627517574564326,.03627517574564327,.03627517574564155,.011000355708060782]])
                np.testing.assert_allclose(q,archived,rtol=1e-8,atol=1e-12)
                result["max_archived_Qv_difference"]=float(np.max(np.abs(q-archived)))
                result["max_global_Qv_difference"]=float(np.max(np.abs(q[:,1:3]-q[:,0,None])))
                archive=json.loads((base/"archive_reference.json").read_text())
                result["archive_svg_exact_match"]={n:hashes[n]==archive["svg_sha256"][n] for n in hashes}
            (data/"verification.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
            print(unit,json.dumps(result))
            if write:
                (VAL/"figures").mkdir(exist_ok=True)
                (base/"outputs").mkdir(exist_ok=True)
                for name in EXPECTED[unit]:
                    shutil.copyfile(work/"first"/name,VAL/"figures"/name)
                for p in data.iterdir():
                    shutil.copyfile(p,base/"outputs"/p.name)
            else:
                for name in EXPECTED[unit]:
                    ET.parse(VAL/"figures"/name)
                print("Existing SVGs parsed; regeneration compared within this environment, not across platforms.")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true",help="Replace generated outputs for selected units after passing tests")
    p.add_argument("--unit", choices=list(EXPECTED), action="append")
    args=p.parse_args()
    verify(args.write, args.unit)
