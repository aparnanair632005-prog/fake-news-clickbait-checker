from dataclasses import dataclass


@dataclass(frozen=True)
class VerificationTemplate:
    name: str
    category: str
    description: str
    checklist: tuple[str, ...]


VERIFICATION_TEMPLATES: dict[str, VerificationTemplate] = {
    "source_check": VerificationTemplate(
        name="source_check",
        category="attribution",
        description="Verify who published the article and whether sources are named.",
        checklist=(
            "Check the website domain and 'About Us' page for ownership details.",
            "Confirm whether named experts, journals, or official agencies are cited.",
            "Be cautious of 'anonymous insiders' or urgent calls to share before deletion.",
        ),
    ),
    "lateral_reading": VerificationTemplate(
        name="lateral_reading",
        category="cross_check",
        description="Cross-check the claim across independent, established outlets.",
        checklist=(
            "Search the core claim or headline in a separate tab.",
            "Check if at least two independent, reputable news organizations report it.",
            "Look for existing fact-checks from established fact-checking sites.",
        ),
    ),
    "date_context": VerificationTemplate(
        name="date_context",
        category="context",
        description="Ensure old news or images aren't being recycled out of context.",
        checklist=(
            "Verify the original publication date and event location.",
            "Confirm whether quotes or statistics are taken from a larger report.",
            "Watch for edited screenshots or recycled photos from past events.",
        ),
    ),
    "health_science": VerificationTemplate(
        name="health_science",
        category="evidence",
        description="Extra checks for medical, miracle-cure, or scientific claims.",
        checklist=(
            "Look for a link or citation to a peer-reviewed study.",
            "Check sample size, limitations, and whether authors note more research is needed.",
            "Be skeptical of 'cures everything' or '100% guaranteed' language.",
        ),
    ),
}


def list_templates() -> list[dict[str, str]]:
    """Return metadata for all available fact-check templates."""
    return [
        {
            "name": tpl.name,
            "category": tpl.category,
            "description": tpl.description,
        }
        for tpl in VERIFICATION_TEMPLATES.values()
    ]


def get_template(name: str) -> VerificationTemplate:
    """Fetch a verification template by name, raising KeyError if unknown."""
    key = name.strip().lower()
    if key not in VERIFICATION_TEMPLATES:
        available = ", ".join(sorted(VERIFICATION_TEMPLATES))
        raise KeyError(f"Unknown verification template '{name}'. Available: {available}")
    return VERIFICATION_TEMPLATES[key]


if __name__ == "__main__":
    for meta in list_templates():
        print(f"- {meta['name']} ({meta['category']}): {meta['description']}")