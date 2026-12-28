import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analyzer.clickbait_detector import analyze_clickbait


def test_detects_high_clickbait() -> None:
    text = "SHOCKING!! You won't believe this miracle secret trick!! Share this immediately!"
    res = analyze_clickbait(text)
    assert res.label == "high"
    assert res.score >= 60
    assert res.exclamation_count == 5


def test_neutral_article_scores_low() -> None:
    text = "Researchers published a peer-reviewed environmental study on December 10, 2026."
    res = analyze_clickbait(text)
    assert res.label == "low"
    assert res.score == 0
    assert res.matched_phrases == ()


if __name__ == "__main__":
    test_detects_high_clickbait()
    test_neutral_article_scores_low()
    print("All 2 clickbait detector tests passed!")