"""Run the real scorer on the two fictional example vendors and write what it printed to session.json.

    python demo/build/capture.py        (from the repo root; standard library plus pytest for the test count)

The recorder replays this file as a terminal. The questions, answers, reports and test count come from the repo's
files and from running vendor_risk.py. Both vendors are fictional.
"""
import csv
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def score(answers: str, vendor: str) -> list[str]:
    p = subprocess.run([sys.executable, "vendor_risk.py", "questionnaire/questions.csv", answers, "--vendor", vendor],
                       cwd=ROOT, capture_output=True, text=True, check=True)
    return p.stdout.rstrip().splitlines()


def main() -> None:
    questions = list(csv.DictReader(open(ROOT / "questionnaire" / "questions.csv", encoding="utf-8")))
    answers = {r["id"]: r for r in csv.DictReader(open(ROOT / "examples" / "scout-answers.csv", encoding="utf-8"))}
    pick = ["D1", "T2", "L1"]
    out = {
        "counts": {"questions": len(questions), "areas": len({q["area"] for q in questions}),
                   "hard_stops": sum(q["hard_stop"] == "yes" for q in questions)},
        "picked": [{k: q[k] for k in ("id", "area", "question", "weight", "hard_stop")} for q in questions if q["id"] in pick],
        "answers": [{"id": i, **{k: answers[i][k] for k in ("answer", "note")}} for i in ("D1", "T2", "L1", "L3")],
        "scout": score("examples/scout-answers.csv", "Scout"),
        "clearpath": score("examples/clearpath-answers.csv", "ClearPath"),
    }
    t = subprocess.run([sys.executable, "-m", "pytest"], cwd=ROOT, capture_output=True, text=True, timeout=300)
    last = t.stdout.strip().splitlines()[-1]
    m = re.search(r"(\d+) passed", last)
    out["tests"] = {"line": last, "passed": int(m.group(1)) if m else 0, "code": t.returncode}
    (ROOT / "demo" / "build" / "session.json").write_text(json.dumps(out, indent=1) + "\n")
    print("captured:", out["counts"], last)


if __name__ == "__main__":
    main()
