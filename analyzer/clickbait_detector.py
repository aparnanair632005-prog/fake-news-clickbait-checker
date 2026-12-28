from dataclasses import dataclass
import re

CLICKBAIT_PHRASES: tuple[str, ...] = (
    r"\byou\s+won'?t\s+believe\b",
    r"\bshocking\b",
    r"\bdoctors?\s+hate\b",
    r"\bone\s+secret\s+trick\b",
    r"\bbefore\s+they\s+delete\s+it\b",
    r"\bshare\s+this\s+immediately\b",
    r"\b100%\s+guaranteed\b",
    r"\bwhat\s+happens\s+next\b",
    r"\bsecret\s+trick\b",
    r"\bmiracle\b",
)


@dataclass(frozen=True)
class ClickbaitResult:
    score: int  # 0 (clean) to 100 (heavily clickbait)
    label: str  # "low" | "moderate" | "high"
    matched_phrases: tuple[str, ...]
    exclamation_count: int
    all_caps_word_count: int


def analyze_clickbait(text: str) -> ClickbaitResult:
    """Detect common clickbait phrases, punctuation abuse, and all-caps emphasis."""
    lowered = text.lower()
    matched: list[str] = []
    for pattern in CLICKBAIT_PHRASES:
        found = re.search(pattern, lowered)
        if found:
            matched.append(found.group(0))

    exclamation_count = text.count("!")
    all_caps_words = re.findall(r"\b[A-Z]{4,}\b", text)
    all_caps_count = len(all_caps_words)

    raw_score = (len(matched) * 20) + (min(exclamation_count, 5) * 5) + (min(all_caps_count, 5) * 4)
    score = min(raw_score, 100)

    if score >= 60:
        label = "high"
    elif score >= 25:
        label = "moderate"
    else:
        label = "low"

    return ClickbaitResult(
        score=score,
        label=label,
        matched_phrases=tuple(matched),
        exclamation_count=exclamation_count,
        all_caps_word_count=all_caps_count,
    )


if __name__ == "__main__":
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    for filename in ("sample_suspicious.txt", "sample_neutral.txt"):
        sample = (root / "examples" / filename).read_text(encoding="utf-8")
        res = analyze_clickbait(sample)
        print(
            f"{filename}: score={res.score}/100 ({res.label}), "
            f"phrases={len(res.matched_phrases)}, !={res.exclamation_count}, CAPS={res.all_caps_word_count}"
        )