# Workspace Pulse

**High-level idea:** a tiny **health CLI** for local dev machines plus **GitHub Actions** that run the same checks on a schedule—so your repo stays green when the automation is real, not from empty commits.

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)](https://github.com/features/actions)

## What it does

- **`python -m pulse`** — runs a fixed checklist (Python version, platform, optional env vars).
- **`python -m pulse --json`** — machine-readable output for scripts or Actions summaries.
- **CI** — on every push/PR and on a **daily schedule** (see `.github/workflows/ci.yml`), Actions runs tests and the pulse CLI. That is legitimate “GitHub activity” tied to **real** runs.

## Why not fake “old” commits or empty daily pushes?

Backdating or empty-commit bots only change how the graph **looks**; reviewers care about **code and demos**. Use real schedules (like this workflow) when you want recurring automation.

## Quick start

```bash
cd workspace-pulse
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pulse
python -m pytest -q
```

## Architecture

```mermaid
flowchart LR
  subgraph local [Local dev]
    CLI[pulse CLI]
  end
  subgraph gh [GitHub]
    GHA[Actions schedule + push]
  end
  CLI --> Checks[checks module]
  GHA --> Checks
  GHA --> Pytest[pytest]
```

## License

MIT.
