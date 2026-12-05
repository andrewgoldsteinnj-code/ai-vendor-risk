import csv
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import vendor_risk as vr  # noqa: E402

QUESTIONS = ROOT / "questionnaire" / "questions.csv"


def qs():
    return vr.load_questions(str(QUESTIONS))


def write_answers(tmp_path, rows):
    p = tmp_path / "answers.csv"
    with open(p, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "answer", "note"])
        w.writerows(rows)
    return str(p)


def all_answers(value):
    return {q.id: (value, "") for q in qs()}


def test_all_yes_is_low_with_no_hard_stops():
    r = vr.score(qs(), all_answers("yes"))
    assert (r.risk_pct, r.tier, r.hard_stops, r.gaps) == (0.0, "Low", [], [])


def test_all_no_is_100_percent_high():
    r = vr.score(qs(), all_answers("no"))
    assert r.risk_pct == 100.0 and r.tier == "High"


def test_missing_answers_count_as_unknown():
    r = vr.score(qs(), {})
    assert r.risk_pct == 100.0
    assert all(a == "unknown" for _, a, _ in r.gaps)


def test_na_is_left_out():
    answers = all_answers("na")
    answers["G2"] = ("yes", "")
    assert vr.score(qs(), answers).risk_pct == 0.0


def test_one_hard_stop_forces_high_even_when_score_is_low():
    answers = all_answers("yes")
    answers["L1"] = ("partial", "")
    r = vr.score(qs(), answers)
    assert r.risk_pct < 20 and r.tier == "High"
    assert [q.id for q, _, _ in r.hard_stops] == ["L1"]


def test_partial_on_non_hard_stop_stays_low():
    answers = all_answers("yes")
    answers["G2"] = ("partial", "")
    r = vr.score(qs(), answers)
    assert r.tier == "Low" and r.hard_stops == []


@pytest.mark.parametrize("pct,tier", [(19.9, "Low"), (20.0, "Medium"), (39.9, "Medium"), (40.0, "High")])
def test_tier_cut_points(pct, tier):
    assert next((n for cut, n in vr.TIERS if pct < cut), vr.HIGH) == tier


def test_bad_answer_value_rejected(tmp_path):
    with pytest.raises(ValueError, match="answer must be"):
        vr.load_answers(write_answers(tmp_path, [["D1", "maybe", ""]]), qs())


def test_unknown_question_id_rejected(tmp_path):
    with pytest.raises(ValueError, match="unknown question"):
        vr.load_answers(write_answers(tmp_path, [["Z9", "yes", ""]]), qs())


def test_cli_returns_2_on_bad_input(tmp_path):
    p = write_answers(tmp_path, [["D1", "maybe", ""]])
    out = subprocess.run([sys.executable, str(ROOT / "vendor_risk.py"), str(QUESTIONS), p],
                         capture_output=True, text=True)
    assert out.returncode == 2 and "error:" in out.stderr


EXAMPLES = [
    ("scout", "Scout agent platform (fictional, tabletop scenario 1)"),
    ("clearpath", "Clearpath Notes (fictional meeting summarizer)"),
]


@pytest.mark.parametrize("name,vendor", EXAMPLES)
def test_example_reports_are_current(name, vendor):
    out = subprocess.run([sys.executable, str(ROOT / "vendor_risk.py"), str(QUESTIONS),
                          str(ROOT / "examples" / f"{name}-answers.csv"), "--vendor", vendor],
                         capture_output=True, text=True, check=True)
    assert out.stdout == (ROOT / "examples" / f"{name}-report.md").read_text()


def test_examples_show_the_range():
    scout = vr.score(qs(), vr.load_answers(str(ROOT / "examples" / "scout-answers.csv"), qs()))
    clear = vr.score(qs(), vr.load_answers(str(ROOT / "examples" / "clearpath-answers.csv"), qs()))
    assert scout.tier == "High" and scout.hard_stops
    assert clear.tier == "Medium" and not clear.hard_stops
