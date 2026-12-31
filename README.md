
# Resume Matcher AI

A reproducible AI-powered resume matching system.

## Features

- Seeded synthetic dataset generation
- 300 synthetic candidates
- 60 synthetic job postings
- 1,200 application outcomes
- Deterministic JSONL outputs
- Automated reproducibility tests

## Requirements

- Python 3.12+
- Git
- VS Code

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/xainy75/resume-matcher-ai
cd resume-matcher-ai
```

### 2. Install dependencies

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Generate datasets

```powershell
python -m matcher.data_gen
```

### Run tests

```powershell
$env:PYTHONPATH = "src"
python -m pytest -v
```

## Project Structure

```text
src/matcher/     Python application
tests/           Automated tests
data/synthetic/  Generated datasets
```

## Reproducibility

All synthetic datasets use a fixed seed (42)
and a fixed reference date.

Two runs with the same seed produce
byte-identical JSONL outputs.

## License

MIT
