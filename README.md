<!-- PCCAS | Password Security Auditing Toolkit -->

<div align="center">

# PCCAS
### Password Cracking & Credential Attack Suite

**A Python-based educational project for password hygiene, local policy validation, synthetic credential-risk demonstrations, and reporting.**

Analyze · Validate · Simulate · Report

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Tests-35%20recorded-2E8B57?style=for-the-badge&logo=pytest&logoColor=white" alt="35 tests recorded" />
  <img src="https://img.shields.io/badge/Scope-Synthetic%20Only-6D28D9?style=for-the-badge" alt="Synthetic data only" />
</p>

[Overview](#overview) · [Features](#features) · [Setup](#setup) · [Usage](#usage) · [Testing](#testing) · [Security scope](#security-scope) · [Documentation](#documentation)

</div>

---

## Overview

**PCCAS (Password Cracking & Credential Attack Suite)** is a modular Python educational project for understanding password hygiene and defensive credential-security concepts through local synthetic examples.

Despite the project title, the current implementation is a **simulation-only educational toolkit**. It does not crack real password hashes, guess passwords against accounts, extract credentials, or interact with authentication services.

> [!IMPORTANT]
> Use synthetic test values only. Never enter real, reused, or production passwords, password dumps, API keys, or tokens. PCCAS does not access real credential stores or send login attempts.

## Features

| Module | Purpose |
|---|---|
| Password analyzer | Estimates sample characteristics and gives improvement guidance |
| Synthetic data generator | Creates fixed, labeled demonstration data |
| Hash-format analyzer | Provides heuristic hints from sample-string structure |
| Resistance / lockout simulator | Demonstrates local concepts and mathematical estimates |
| Policy checker | Evaluates synthetic samples against configured local rules |
| Mock credential lab | Shows Linux / Windows record placeholders and evaluates mock risk labels |
| Report generator | Writes JSON and plain-text demonstration reports |

### Workflow

```text
main.py
  ├── Synthetic test-data generator
  ├── Password analyzer
  ├── Password policy checker
  ├── Hash-format analyzer
  ├── Resistance / lockout simulator
  └── Mock credential lab
          |
          v
    Report generator
       ├── JSON report
       └── TXT report
```

See [System Architecture and Workflow](docs/FLOWCHART.md) for the full Mermaid diagrams.

## Project structure

```text
PCCAS/
├── .github/
│   └── workflows/
│       └── ci.yml
├── data/
│   ├── dictionary_demo.json
│   ├── hash_samples.json
│   └── test_cases.json
├── docs/
│   ├── FLOWCHART.md
│   ├── PRESENTATION_OUTLINE.md
│   ├── PROJECT_DOCUMENTATION.md
│   └── SUBMISSION_CHECKLIST.md
├── evidence/
│   ├── README.md
│   └── screenshots/
│       └── README.md
├── modules/
│   ├── attack_simulator.py
│   ├── credential_lab.py
│   ├── dictionary_generator.py
│   ├── hash_format_analyzer.py
│   ├── password_analyzer.py
│   ├── policy_checker.py
│   └── report_generator.py
├── tests/
│   ├── test_attack_simulator.py
│   ├── test_dictionary_generator.py
│   ├── test_hash_format_analyzer.py
│   ├── test_main.py
│   ├── test_password_analyzer.py
│   ├── test_policy_checker.py
│   └── test_report_generator.py
├── main.py
└── requirements.txt
```

Generated reports are written to the local `reports/` directory. They may be excluded from version control; review them before sharing.

## Requirements

- Python 3.10 or newer
- pip
- Git

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Arnav123gupta/Password-Cracking-Credential-Attack-Suite.git
cd Password-Cracking-Credential-Attack-Suite
```

### 2. Create and activate a virtual environment

**Linux / Kali Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the local demonstration from the repository root:

```bash
python main.py
```

The program uses local synthetic examples and does not need an external account, network target, or authentication service.

### Generated reports

- `reports/pccas_report.json` — structured report output.
- `reports/pccas_report.txt` — readable text summary.

## Testing

Run the automated tests:

```bash
python -m pytest -v
```

A previously recorded local run reported **35 passed**. Re-run the tests on the revision being submitted and use the current terminal output as evidence.

Optional project checks, when the tools are installed:

```bash
python -m compileall -q main.py modules tests
bandit -r main.py modules -ll
pip-audit
```

The recorded documentation snapshot reports a passing compilation check, no Bandit issues after narrowly scoped annotations for fixed synthetic fixtures, and no known dependency vulnerabilities in the pip-audit run. These results apply only to the tested revision and environment. Re-run checks before submission.

## Security scope

PCCAS is intentionally limited to local defensive education:

- Synthetic test values and mock records only.
- No reading of `/etc/shadow` or Windows SAM/SYSTEM credential stores.
- No extraction or processing of real credentials.
- No real password guessing, cracking, or login attempts.
- No external authentication endpoints or account access.
- Hash-format hints are heuristic and are not cryptographic verification.
- Resistance estimates are mathematical illustrations, not cracking operations.

Do not use PCCAS with real accounts or secrets.

## Documentation

- [Full project documentation](docs/PROJECT_DOCUMENTATION.md)
- [System architecture and workflow](docs/FLOWCHART.md)
- [Final presentation plan](docs/PRESENTATION_OUTLINE.md)
- [Evidence capture guide](evidence/README.md)
- [Submission checklist](docs/SUBMISSION_CHECKLIST.md)

## Roadmap

- [ ] Expand boundary-condition tests.
- [ ] Document policy configuration options.
- [ ] Add an optional HTML report format using synthetic results.
- [ ] Add reproducible CI checks.
- [ ] Add genuine screenshots captured from a local run.

## Disclaimer

PCCAS is an educational project for defensive security awareness. Use synthetic data only. It is not a production credential-auditing platform or a substitute for a professional security assessment.
