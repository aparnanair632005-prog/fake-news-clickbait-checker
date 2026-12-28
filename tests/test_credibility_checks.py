import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analyzer.credibility_checks import run_credibility_checks


def test_flags_suspicious_article() -> None:
    text = "Anonymous insiders claim it cures everything while mainstream media refuses to cover it."
    rules = {f.rule for f in run_credibility_checks(text) if f.kind == "red_flag"}
    assert {"ANONYMOUS_SOURCE", "ABSOLUTE_CLAIM", "CONSPIRACY_FRAMING"} <= rules


def test_detects_positive_signals_in_neutral_article() -> None:
    text = (
        "A peer-reviewed study in the Journal of Environmental Studies on December 10, 2026 "
        "noted that further data is needed."
    )
    rules = {f.rule for f in run_credibility_checks(text) if f.kind == "positive_signal"}
    assert {"PEER_REVIEWED", "DATED_EVENT", "MEASURED_LANGUAGE"} <= rules


if __name__ == "__main__":
    test_flags_suspicious_article()
    test_detects_positive_signals_in_neutral_article()
    print("All 2 credibility check tests passed!")