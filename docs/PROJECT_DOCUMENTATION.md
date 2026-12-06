# PCCAS — Password Cracking & Credential Attack Suite

## 1. Project Overview

**PCCAS (Password Cracking & Credential Attack Suite)** is a Python-based educational project for studying password hygiene, password-policy validation, hash-format structure, and credential-security risk indicators.

The implementation is intentionally **simulation-only**. It uses fixed synthetic examples and mock records to demonstrate defensive security concepts. It does not perform operational password cracking, generate real password-guessing attempts, access account credential stores, or communicate with authentication services.

## 2. Problem Statement

Weak password choices, password reuse, inconsistent password policies, and missing multi-factor authentication can increase account-security risk. Students need a controlled way to understand these concepts without testing real accounts or handling real credentials.

PCCAS addresses this learning need through local analysis modules, synthetic datasets, mathematical estimates, mock risk assessments, and generated reports.

## 3. Project Objectives

- Demonstrate password-strength characteristics using synthetic sample values.
- Validate sample values against configurable local password-policy rules.
- Explain hash-format structure through heuristic analysis of sample strings.
- Generate labeled synthetic test data for repeatable demonstrations.
- Explain Linux Shadow and Windows SAM record concepts using placeholders only.
- Estimate theoretical search-space size mathematically, without attempting guesses.
- Demonstrate account-risk indicators using mock labels and MFA flags.
- Produce JSON and plain-text reports for review.
- Support repeatable verification through automated tests and static checks.

## 4. Scope and Safety Boundaries

PCCAS is designed for local educational use and defensive awareness.

**Included**
- Synthetic test values and mock credential records.
- Local password analysis and policy checks.
- Structural hash-format hints.
- Mathematical search-space estimates.
- Simulated resistance and lockout concepts.
- JSON and TXT report generation.

**Not included**
- Reading `/etc/shadow` or Windows SAM/SYSTEM credential stores.
- Extracting, collecting, or processing real account credentials.
- Guessing passwords against accounts or services.
- Cracking real password hashes.
- Sending login attempts or interacting with external authentication endpoints.
- Using leaked password dumps or operational credential lists.

Do not enter real passwords, API keys, tokens, or other secrets into the project.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Main implementation language |
| Standard library | JSON handling, filesystem operations, and report output |
| pytest | Automated unit and integration tests |
| Bandit | Python source security linting |
| pip-audit | Dependency vulnerability audit |
| Git and GitHub | Version control and source hosting |

The project is designed to run locally on Linux/Kali, macOS, and Windows with a supported Python installation.

## 6. System Modules

### 6.1 Password Analyzer — `modules/password_analyzer.py`
Reviews a supplied synthetic sample using characteristics such as length and character variety. Returns an approximate rating and improvement guidance. Its score is educational and is not a guarantee of real-world password security.

### 6.2 Synthetic Test-Data Generator — `modules/dictionary_generator.py`
Creates a small, fixed dataset of synthetic examples with expected categories. The companion demonstration dataset contains pattern labels and risk labels rather than an operational password-guessing list.

### 6.3 Hash-Format Analyzer — `modules/hash_format_analyzer.py`
Examines sample-string characteristics such as length and hexadecimal structure to provide possible format hints. These hints are heuristic and cannot definitively identify an algorithm.

### 6.4 Resistance and Lockout Simulation — `modules/attack_simulator.py`
Demonstrates resistance and lockout concepts locally. The search-space estimator calculates a theoretical number of combinations from stated assumptions; it does not generate candidates, perform guesses, or authenticate to a service.

### 6.5 Password Policy Checker — `modules/policy_checker.py`
Checks synthetic sample values against the project's configured local policy requirements and reports whether the sample meets those rules.

### 6.6 Mock Credential Lab — `modules/credential_lab.py`
Displays illustrative Linux Shadow and Windows SAM record concepts using explicit placeholders. It also evaluates mock records with labels such as common, reused, or unique and a Boolean MFA indicator. It does not access operating-system credential stores.

### 6.7 Report Generator — `modules/report_generator.py`
Combines the analysis results and writes a structured JSON report and a readable TXT report under the local `reports/` directory.

### 6.8 Main Entry Point — `main.py`
Coordinates the demonstration workflow, calls the modules, prints a summary, and invokes report generation.

## 7. System Workflow

1. Start the application from `main.py`.
2. Create or load the fixed synthetic test dataset.
3. Run password-strength analysis on the built-in demonstration sample.
4. Check the sample against local policy rules.
5. Analyze the structure of a synthetic hash-like string.
6. Run the local resistance/lockout simulation and mathematical estimate.
7. Display placeholder platform examples.
8. Assess mock credential-risk labels and MFA flags.
9. Generate JSON and TXT reports.
10. Display completion status.

See [FLOWCHART.md](FLOWCHART.md) for the Mermaid architecture and workflow diagrams.

## 8. Project Structure

The following is the repository structure at the time this documentation was updated:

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

Generated report files are local runtime outputs and may be excluded from version control.

## 9. Installation and Execution

### Prerequisites
- Python 3.10 or newer
- pip
- Git

### Clone the repository

```bash
git clone https://github.com/Arnav123gupta/Password-Cracking-Credential-Attack-Suite.git
cd Password-Cracking-Credential-Attack-Suite
```

### Create a virtual environment

Linux/Kali/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the demonstration

```bash
python main.py
```

The application runs locally and uses synthetic examples. It does not require an external account or authentication service.

## 10. Testing and Verification

Run the automated test suite:

```bash
python -m pytest -v
```

Additional project checks used during the recorded local verification:

```bash
python -m compileall -q main.py modules tests
bandit -l -r main.py modules
pip-audit
```

### Recorded verification snapshot

The local verification output shared during project development reported:

| Check | Recorded result |
|---|---:|
| pytest | 35 passed |
| Bandit after fixture annotations | 0 reported issues |
| pip-audit | No known vulnerabilities found |
| Python compilation | Passed |

These are recorded results from the tested local revision and environment, not a guarantee for every future revision. Re-run the checks on the exact revision being submitted and use the new output as current evidence.

Bandit findings for fixed synthetic fixture values were annotated with narrowly scoped `# nosec B105` comments and explanatory reasons. This suppresses those specific findings; it does not mean Bandit independently proves the values harmless.

## 11. Output and Reports

The demonstration writes:

- `reports/pccas_report.json` — machine-readable analysis output.
- `reports/pccas_report.txt` — human-readable summary.

These reports describe the synthetic demonstration run. Inspect generated files before sharing them and ensure that no real credentials or secrets have been added.

## 12. Limitations

- Password-strength ratings are approximate and depend on simplified rules.
- A small synthetic dataset cannot represent the full range of human password choices.
- Hash-format analysis is structural and heuristic, not cryptographic verification.
- Mathematical search-space estimates depend on the stated length and character-pool assumptions.
- Simulated lockout behavior does not represent every real platform's authentication controls.
- Mock risk labels are illustrative and do not establish the security state of a real account.
- The recorded test and audit results apply to the tested revision and environment only.

PCCAS is an educational project, not a production credential-auditing platform or a substitute for a professional security assessment.

## 13. Future Improvements

- Add clearer configuration documentation for password-policy rules.
- Expand unit tests for boundary conditions and malformed synthetic inputs.
- Add an optional HTML report format using only synthetic results.
- Add a reproducible CI workflow for tests and static checks.
- Capture reviewed screenshots of the actual local application output.
- Improve accessibility and presentation materials.

## 14. Conclusion

PCCAS brings several foundational password-security concepts into one controlled Python demonstration. Its modular design, synthetic datasets, automated tests, and report generation make it suitable for educational demonstrations of password hygiene and defensive policy concepts while avoiding real credential access or authentication attempts.

## 15. Disclaimer

This project is provided for educational and defensive security awareness. Use only synthetic data in the demonstration. Do not use the project to access, test, or attempt to authenticate to accounts or systems without explicit authorization.
