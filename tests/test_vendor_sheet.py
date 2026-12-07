import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import vendor_risk as vr  # noqa: E402

SHEET = ROOT / "examples" / "vendor-sheet.csv"


def test_committed_sheet_matches_generator():
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "export_vendor_sheet.py")],
                         capture_output=True, text=True, check=True)
    assert out.stdout == SHEET.read_text(encoding="utf-8")


def test_sheet_has_one_row_per_question_and_hides_the_scoring():
    rows = list(csv.DictReader(open(SHEET, newline="", encoding="utf-8")))
    qs = vr.load_questions(str(ROOT / "questionnaire" / "questions.csv"))
    assert [r["id"] for r in rows] == [q.id for q in qs]
    for banned in ("weight", "hard_stop", "nist_ai_rmf", "iso_42001_annex_a", "sr_26_2_principle"):
        assert banned not in rows[0]
    assert all(r["answer"] == "" for r in rows)


def test_filled_sheet_scores_like_the_matching_answers_file(tmp_path):
    qs = vr.load_questions(str(ROOT / "questionnaire" / "questions.csv"))
    answers = vr.load_answers(str(ROOT / "examples" / "scout-answers.csv"), qs)
    filled = tmp_path / "filled.csv"
    rows = list(csv.DictReader(open(SHEET, newline="", encoding="utf-8")))
    with open(filled, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            a, n = answers[r["id"]]
            w.writerow({**r, "answer": a, "note": n})
    got = vr.score(qs, vr.load_answers(str(filled), qs))
    want = vr.score(qs, answers)
    assert got == want
