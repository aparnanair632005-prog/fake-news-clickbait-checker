from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analyzer.clickbait_detector import analyze_clickbait
from analyzer.credibility_checks import run_credibility_checks


def build_credibility_report(
    text: str,
    title: str = "Fake News & Clickbait Analysis Report",
) -> str:
    """Build a Markdown report combining clickbait scoring and credibility signals."""
    cb = analyze_clickbait(text)
    findings = run_credibility_checks(text)

    red_flags = [f for f in findings if f.kind == "red_flag"]
    positives = [f for f in findings if f.kind == "positive_signal"]
    phrases_display = ", ".join(cb.matched_phrases) if cb.matched_phrases else "None"

    lines = [
        f"# {title}",
        "",
        "## Clickbait Score",
        f"- **Score:** {cb.score}/100 ({cb.label.upper()} risk)",
        f"- **Matched phrases:** {phrases_display}",
        f"- **Exclamation marks:** {cb.exclamation_count}",
        f"- **All-caps words (4+ chars):** {cb.all_caps_word_count}",
        "",
        "## Red Flags",
    ]

    if not red_flags:
        lines.append("- No credibility red flags detected.")
    else:
        for item in red_flags:
            lines.append(f"- `{item.rule}`: {item.message}")

    lines.extend(["", "## Positive Credibility Signals"])
    if not positives:
        lines.append("- No positive credibility signals detected.")
    else:
        for item in positives:
            lines.append(f"- `{item.rule}`: {item.message}")

    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sample_path = ROOT_DIR / "examples" / "sample_suspicious.txt"
    print(
        build_credibility_report(
            sample_path.read_text(encoding="utf-8"),
            title="Analysis: sample_suspicious.txt",
        )
    )