import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from formatter.report_formatter import build_credibility_report


def test_build_credibility_report_includes_sections() -> None:
    text = "SHOCKING!! Anonymous insiders say it cures everything!!"
    report = build_credibility_report(text, title="Suspicious Sample")

    assert "# Suspicious Sample" in report
    assert "## Clickbait Score" in report
    assert "ANONYMOUS_SOURCE" in report
    assert "## Positive Credibility Signals" in report


if __name__ == "__main__":
    test_build_credibility_report_includes_sections()
    print("All 1 report formatter tests passed!")