from dataclasses import dataclass
import re

_RED_FLAG_PATTERNS: dict[str, tuple[str, str]] = {
    "ANONYMOUS_SOURCE": (
        r"\banonymous\s+(?:insiders?|sources?|experts?)\b",
        "Relies on unnamed/anonymous sources instead of verifiable attribution.",
    ),
    "CONSPIRACY_FRAMING": (
        r"\bmainstream\s+media\s+(?:refuses|won'?t|hides?)\b|\bbefore\s+they\s+delete\b",
        "Uses suppressive/conspiracy framing to discourage independent verification.",
    ),
    "ABSOLUTE_CLAIM": (
        r"\bcures?\s+everything\b|\b100%\s+guaranteed\b|\bworks?\s+for\s+everyone\b",
        "Makes an absolute claim without nuance, limits, or supporting evidence.",
    ),
}

_POSITIVE_SIGNAL_PATTERNS: dict[str, tuple[str, str]] = {
    "PEER_REVIEWED": (
        r"\bpeer[- ]reviewed\b|\bjournal\s+of\b",
        "References peer-reviewed research or a named journal.",
    ),
    "DATED_EVENT": (
        r"\b(?:january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{1,2},\s+\d{4}\b",
        "Includes a specific publication or event date.",
    ),
    "MEASURED_LANGUAGE": (
        r"\bfurther\s+.*\s+needed\b|\bnoted\s+that\b|\bstudy\s+analyzed\b",
        "Uses measured, evidence-based reporting language.",
    ),
}


@dataclass(frozen=True)
class CredibilityFinding:
    rule: str
    kind: str  # "red_flag" | "positive_signal"
    message: str


def run_credibility_checks(text: str) -> list[CredibilityFinding]:
    """Scan text for red flags and positive credibility cues."""
    lowered = text.lower()
    findings: list[CredibilityFinding] = []

    for rule, (pattern, message) in _RED_FLAG_PATTERNS.items():
        if re.search(pattern, lowered):
            findings.append(CredibilityFinding(rule=rule, kind="red_flag", message=message))

    for rule, (pattern, message) in _POSITIVE_SIGNAL_PATTERNS.items():
        if re.search(pattern, lowered):
            findings.append(CredibilityFinding(rule=rule, kind="positive_signal", message=message))

    return findings


if __name__ == "__main__":
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    for filename in ("sample_suspicious.txt", "sample_neutral.txt"):
        print(f"=== {filename} ===")
        sample = (root / "examples" / filename).read_text(encoding="utf-8")
        for item in run_credibility_checks(sample):
            print(f"[{item.kind.upper()}] {item.rule}: {item.message}")