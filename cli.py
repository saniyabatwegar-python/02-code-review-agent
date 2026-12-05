import argparse
from pathlib import Path

from src.config import load_settings
from src.reviewer import CodeReviewAgent
from src.schemas import CodeReviewReport

DEFAULT_SAMPLE_CODE = """def calculate_average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)
"""

EXTENSION_TO_LANGUAGE = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".java": "Java",
    ".cpp": "C++",
    ".c": "C",
    ".go": "Go",
    ".rs": "Rust",
}


def format_report(report: CodeReviewReport, source_name: str) -> str:
    lines = [
        f"=== AI Code Review Report ({source_name}) ===",
        f"Summary       : {report.summary}",
        f"Quality Score : {report.quality_score}/10",
        "",
        "Bugs & Edge Cases:",
    ]
    if report.bugs_or_edge_cases:
        lines.extend(f"  - {item}" for item in report.bugs_or_edge_cases)
    else:
        lines.append("  - None identified.")

    lines.append("")
    lines.append("Suggested Improvements:")
    if report.improvements:
        lines.extend(f"  - {item}" for item in report.improvements)
    else:
        lines.append("  - None.")

    lines.extend([
        "",
        "Refactored Code:",
        report.refactored_code,
    ])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Code Review Agent CLI")
    parser.add_argument(
        "file_path",
        nargs="?",
        help="Optional path to a code file to review",
    )
    parser.add_argument(
        "--language",
        default=None,
        help="Optional language name (auto-detected from file extension)",
    )
    args = parser.parse_args()

    try:
        settings = load_settings()
        agent = CodeReviewAgent(settings)

        if args.file_path:
            target = Path(args.file_path)
            if not target.exists() or not target.is_file():
                print(f"Error: File not found -> {target}")
                return
            code = target.read_text(encoding="utf-8")
            source_name = str(target)
            language = args.language or EXTENSION_TO_LANGUAGE.get(
                target.suffix.lower(), "Code"
            )
        else:
            code = DEFAULT_SAMPLE_CODE
            source_name = "sample_calculate_average"
            language = args.language or "Python"

        report = agent.review(code=code, language=language, source_name=source_name)
        print(format_report(report, source_name))
    except ValueError as exc:
        print(f"Input/Config Error: {exc}")
    except Exception as exc:
        print(f"Review failed: {exc}")


if __name__ == "__main__":
    main()