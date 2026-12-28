import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from templates.verification_templates import get_template, list_templates


def test_list_templates_contains_expected() -> None:
    names = {item["name"] for item in list_templates()}
    assert {"source_check", "lateral_reading", "date_context", "health_science"} <= names


def test_get_template_and_missing_key() -> None:
    tpl = get_template("health_science")
    assert len(tpl.checklist) >= 3

    try:
        get_template("unknown_check")
        assert False, "Expected KeyError for unknown template"
    except KeyError:
        pass


if __name__ == "__main__":
    test_list_templates_contains_expected()
    test_get_template_and_missing_key()
    print("All 2 verification template tests passed!")