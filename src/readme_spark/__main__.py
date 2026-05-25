from __future__ import annotations

import argparse
from pathlib import Path


PROJECT_NAME = 'README Spark'
PROJECT_SUMMARY = 'Generate a concise README quality score and improvement checklist.'


def score_text(text: str) -> tuple[int, list[str]]:
    score = 40
    actions: list[str] = []
    if len(text) >= 500:
        score += 20
    else:
        actions.append("expand the README with a concrete usage example")
    if "```" in text:
        score += 15
    else:
        actions.append("add a terminal command or code block")
    if "http" in text or "screenshot" in text.lower():
        score += 15
    else:
        actions.append("add a screenshot, demo link, or repository URL")
    if "license" in text.lower():
        score += 10
    else:
        actions.append("mention the license")
    return min(score, 100), actions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=PROJECT_SUMMARY)
    parser.add_argument("path", nargs="?", help="README or text file to inspect")
    args = parser.parse_args(argv)

    if args.path:
        text = Path(args.path).read_text(encoding="utf-8")
    else:
        text = PROJECT_SUMMARY

    score, actions = score_text(text)
    print(f"{PROJECT_NAME}")
    print(f"Launch score: {score}/100")
    if actions:
        print(f"Next action: {actions[0]}.")
    else:
        print("Next action: publish and share the demo.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
