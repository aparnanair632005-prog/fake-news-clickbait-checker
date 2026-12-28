import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.service import evaluate_article_file, evaluate_article_payload


def test_evaluate_payload_is_json_serializable() -> None:
    text = "SHOCKING!! Anonymous insiders claim this miracle trick works!"
    payload = evaluate_article_payload(
        text,
        title="Test Suspicious",
        template_name="source_check",
    )

    encoded = json.dumps(payload)
    decoded = json.loads(encoded)
    assert decoded["clickbait"]["label"] in {"moderate", "high"}
    assert decoded["template"]["name"] == "source_check"


def test_evaluate_sample_files() -> None:
    suspicious = ROOT_DIR / "examples" / "sample_suspicious.txt"
    neutral = ROOT_DIR / "examples" / "sample_neutral.txt"

    res_susp = evaluate_article_file(suspicious)
    res_neut = evaluate_article_file(neutral)

    assert res_susp["clickbait"]["score"] > res_neut["clickbait"]["score"]


if __name__ == "__main__":
    test_evaluate_payload_is_json_serializable()
    test_evaluate_sample_files()
    print("All 2 service tests passed!")