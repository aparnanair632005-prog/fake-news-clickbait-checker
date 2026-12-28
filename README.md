# Fake News & Clickbait Checker

A modular, zero-dependency Python CLI tool that scores headlines and articles for clickbait phrasing, flags credibility red flags, highlights positive reporting cues, and generates clean Markdown reports with actionable fact-check checklists.

## Features
- **Clickbait Detector (`analyzer/clickbait_detector.py`)**: Scores text (0–100) for sensational phrases, excessive exclamation marks, and all-caps shouting, classifying risk as `low`, `moderate`, or `high`.
- **Credibility Checks (`analyzer/credibility_checks.py`)**: Flags red flags (`ANONYMOUS_SOURCE`, `CONSPIRACY_FRAMING`, `ABSOLUTE_CLAIM`) and detects positive credibility signals (`PEER_REVIEWED`, `DATED_EVENT`, `MEASURED_LANGUAGE`).
- **Verification Templates (`templates/verification_templates.py`)**: Reusable fact-check checklists (`source_check`, `lateral_reading`, `date_context`, `health_science`).
- **Markdown Report Formatter (`formatter/report_formatter.py`)**: Combines clickbait scores, red flags, and positive signals into a structured Markdown analysis report.
- **Service & CLI (`app/service.py`)**: JSON-ready entry point supporting custom text files, optional verification checklist attachment, and `--json` output.
- **CI Ready**: Automated unit tests via GitHub Actions (`.github/workflows/ci.yml`).

## Project Structure
```text
fake-news-clickbait-checker/
├── .github/workflows/ci.yml
├── analyzer/
│   ├── clickbait_detector.py
│   └── credibility_checks.py
├── app/
│   └── service.py
├── examples/
│   ├── sample_neutral.txt
│   └── sample_suspicious.txt
├── formatter/
│   └── report_formatter.py
├── templates/
│   └── verification_templates.py
├── tests/
│   ├── test_clickbait_detector.py
│   ├── test_credibility_checks.py
│   ├── test_report_formatter.py
│   ├── test_service.py
│   └── test_verification_templates.py
├── .gitignore
└── README.md