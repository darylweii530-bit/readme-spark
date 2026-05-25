# v0.1.0

Initial release of README Spark.

README Spark is a small Python CLI that scores a README and prints a short improvement checklist for maintainers preparing to launch a GitHub repository.

## Highlights

- Generate a concise README launch score
- Get a practical next action for improving the GitHub first screen
- Run against the current project or a specific README file
- Works as a local Python CLI with no external service required
- Includes English and Chinese README documentation

## Quick start

```bash
python -m pip install -e .
python -m readme_spark README.md
```

Or use the console script:

```bash
readme-spark README.md
```

## Why this release matters

A clear README can make a project easier to understand, try, share, and star. This first version focuses on the fast checks maintainers can run before publishing: clarity, quick start, demo signal, and next-step guidance.

## Validation

Tested with:

```bash
python -m pytest -q
```
