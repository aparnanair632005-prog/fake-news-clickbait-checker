import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analyzer.clickbait_detector import analyze_clickbait
from analyzer.credibility_checks import run_credibility_checks
from formatter.report_formatter import build_credibility_report
from templates.verification_templates import get_template, list_templates


def evaluate_article_payload(
    text: str,
    title: str = "Fake News & Clickbait Analysis Report",
    template_name: str | None = None,
) -> dict:
    """Return a JSON-serializable evaluation payload for news/article text."""
    clickbait = analyze_clickbait(text)
    findings = run_credibility_checks(text)
    report = build_credibility_report(text, title=title)

    template_payload = None
    if template_name:
        tpl = get_template(template_name)
        template_payload = asdict(tpl)

    return {
        "title": title,
        "clickbait": asdict(clickbait),
        "credibility_findings": [asdict(item) for item in findings],
        "markdown_report": report,
        "template": template_payload,
        "available_templates": list_templates(),
    }


def evaluate_article_file(
    article_path: str | Path,
    template_name: str | None = None,
) -> dict:
    """Load an article text file from disk and run evaluation."""
    path = Path(article_path)
    text = path.read_text(encoding="utf-8")
    return evaluate_article_payload(
        text=text,
        title=f"Analysis: {path.name}",
        template_name=template_name,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Fake News & Clickbait Checker")
    parser.add_argument(
        "--file",
        default=str(ROOT_DIR / "examples" / "sample_suspicious.txt"),
        help="Path to article text file",
    )
    parser.add_argument(
        "--template",
        help="Optional verification checklist template name to attach",
    )
    parser.add_argument("--json", action="store_true", help="Print full JSON output")
    args = parser.parse_args()

    payload = evaluate_article_file(args.file, template_name=args.template)
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(payload["markdown_report"])
        if payload["template"]:
            print(f"--- Verification Checklist: {payload['template']['name']} ---")
            for step in payload["template"]["checklist"]:
                print(f"- [ ] {step}")


if __name__ == "__main__":
    main()