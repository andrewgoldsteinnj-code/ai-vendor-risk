"""Write a vendor-facing answer sheet from the questionnaire.

The sheet has the question and the evidence to attach, with blank answer and
note columns. It leaves out weights, hard stops and framework IDs so a vendor
answers the question, not the score. The filled sheet loads straight into
vendor_risk.py as the answers file (the extra columns are ignored).

    python scripts/export_vendor_sheet.py > examples/vendor-sheet.csv
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = ["id", "area", "question", "evidence_to_attach", "answer", "note"]


def build_rows(questions_path: Path) -> list[list[str]]:
    with open(questions_path, newline="", encoding="utf-8") as f:
        return [[r["id"], r["area"], r["question"], r["evidence"], "", ""] for r in csv.DictReader(f)]


def main() -> int:
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(HEADER)
    w.writerows(build_rows(ROOT / "questionnaire" / "questions.csv"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
