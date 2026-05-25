# Launch

## Positioning

README Spark is a tiny CLI for maintainers who want to know whether their README is launch-ready before posting a GitHub repo publicly.

## One-liner

Score your README and get the next fixes before you launch on GitHub.

## GitHub description

A tiny Python CLI that scores your README and suggests the next fixes before you launch on GitHub.

## Topics

- readme
- readme-generator
- readme-checker
- github
- github-readme
- developer-tools
- cli
- python
- open-source
- launch-checklist
- project-health
- markdown
- maintainers
- repository-audit

## Suggested first issue ideas

- Add scoring details for each README section
- Add JSON output for CI usage
- Add support for checking badges, screenshots, and license links
- Add a `--strict` mode for launch reviews
- Add example README fixtures for popular project types

## Demo script

```bash
python -m pip install -e .
python -m readme_spark README.md
```

Expected style of output:

```text
Launch score: 82/100
Next action: add a screenshot or terminal demo.
```

## Launch checklist

- README explains the tool in the first 10 seconds
- Quick Start is visible without scrolling too far
- Example output is included
- English and Chinese README files are cross-linked
- Release notes are ready
- Share posts are ready for social channels
