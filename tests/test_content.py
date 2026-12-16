import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and ".pytest_cache" not in p.parts]
ROWS = list(csv.DictReader(open(ROOT / "questionnaire" / "questions.csv", encoding="utf-8")))
RMF = re.compile(r"^(GOVERN|MAP|MEASURE|MANAGE) \d+\.\d+(; (GOVERN|MAP|MEASURE|MANAGE) \d+\.\d+)*$")
ISO = re.compile(r"^A\.([2-9]|10)(, A\.([2-9]|10))*$")
PRINCIPLES = {"Governance", "Effective challenge", "Conceptual soundness", "Outcomes analysis", "Ongoing monitoring"}


def test_no_em_dashes():
    files = DOCS + [ROOT / "questionnaire" / "questions.csv"]
    bad = [str(p.relative_to(ROOT)) for p in files if "—" in p.read_text(encoding="utf-8")]
    assert not bad, bad


def test_relative_links_resolve():
    broken = []
    for p in DOCS:
        for t in re.findall(r"\]\(([^)#\s]+)\)", p.read_text(encoding="utf-8")):
            if "://" not in t and not (p.parent / t).exists():
                broken.append(f"{p.relative_to(ROOT)} -> {t}")
    assert not broken, broken


def test_every_question_is_mapped_and_well_formed():
    for r in ROWS:
        assert re.fullmatch(r"[DMSTLGX]\d", r["id"]), r["id"]
        assert r["question"].endswith("?"), r["id"]
        assert r["evidence"], r["id"]
        assert RMF.match(r["nist_ai_rmf"]), r["id"]
        assert ISO.match(r["iso_42001_annex_a"]), r["id"]
        assert r["sr_26_2_principle"] in PRINCIPLES, r["id"]


def test_hard_stops_match_scoring_doc():
    stops = {r["id"] for r in ROWS if r["hard_stop"] == "yes"}
    doc = (ROOT / "docs" / "scoring.md").read_text()
    assert stops == {"D1", "S4", "T2", "L1", "L3"}
    assert all(s in doc for s in stops)


def test_readme_names_reviewer_and_limits():
    text = (ROOT / "README.md").read_text()
    assert "Built with Claude Code, reviewed by Andrew Goldstein" in text
    assert "## Known limits" in text


def test_one_pager_ids_exist():
    ids = {r["id"] for r in ROWS}
    text = (ROOT / "docs" / "one-page.md").read_text()
    cited = set(re.findall(r"\b([DMSTLGX]\d)\b", text))
    assert cited and cited <= ids, cited - ids
    stops = {r["id"] for r in ROWS if r["hard_stop"] == "yes"}
    assert stops <= cited


def test_every_nist_subcategory_is_in_the_checked_list():
    import csv as _csv
    checked = {r["subcategory"] for r in _csv.DictReader(open(ROOT / "questionnaire" / "nist_ai_rmf_checked.csv", encoding="utf-8"))}
    used = {s.strip() for r in ROWS for s in r["nist_ai_rmf"].split(";")}
    assert used <= checked, sorted(used - checked)
    assert checked <= used, f"checked but unused: {sorted(checked - used)}"


def test_freddie_mapping_states_what_was_checked_and_uses_real_question_ids():
    text = (ROOT / "docs" / "freddie-mac-1302-8-mapping.md").read_text(encoding="utf-8")
    assert "Bulletin 2025-16 only partly read" in text
    assert "not legal advice" in text
    ids = {r["id"] for r in ROWS}
    used = set(re.findall(r"\b[DMSTLGX]\d\b", text))
    assert used and used <= ids, used - ids
