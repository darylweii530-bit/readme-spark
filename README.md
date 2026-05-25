# README Spark

[中文说明](README.zh-CN.md)

Score your README before you launch. README Spark is a tiny Python CLI that reads a README, gives it a concise quality score, and prints the next fixes that make your GitHub first screen easier to understand.

```text
Launch score: 82/100
Next action: add a screenshot or terminal demo.
```

## Why

Your README is often the first screen people see before they decide whether to try, share, or star a project. README Spark helps maintainers catch the simple launch blockers: unclear value, missing quick start, no demo, weak trust signals, or no next action.

## Quick start

```bash
python -m pip install -e .
python -m readme_spark
python -m readme_spark README.md
```

Or, after installing the package in editable mode:

```bash
readme-spark README.md
```

## What it checks

- Clear project purpose in the first screen
- Quick start instructions
- Example output or demo signal
- Practical launch-readiness hints
- A short improvement checklist for maintainers

## Example output

```text
Launch score: 82/100
Next action: add a screenshot or terminal demo.
```

## Who it is for

- Open-source maintainers preparing a new repository
- Indie hackers polishing a launch page
- Developer-tool authors who want a clearer GitHub first impression
- Contributors reviewing README quality before publishing

## Philosophy

README Spark is intentionally small. It does not try to replace human taste, branding, or full documentation review. It focuses on the fast, fixable things that help a visitor understand a project in seconds.

## Development

```bash
python -m pip install -e .
python -m pytest -q
```

## License

MIT
