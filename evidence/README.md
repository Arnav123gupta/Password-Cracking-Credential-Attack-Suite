# PCCAS Evidence Capture Guide

This directory is reserved for genuine evidence captured from the local Kali Linux execution of PCCAS.

## Evidence files to add

Create the `screenshots/` subfolder and place the original screenshots there:

| Suggested filename | What it should show |
|---|---|
| `01-main-execution.png` | Terminal running `python main.py`, including the synthetic-use notice and completion message |
| `02-pytest-results.png` | Current output of `python -m pytest -v` |
| `03-generated-json-report.png` | Actual `reports/pccas_report.json` opened in a readable editor or terminal |
| `04-generated-text-report.png` | Actual `reports/pccas_report.txt` opened in a readable editor or terminal |
| `05-security-checks.png` | Current compile, Bandit, and pip-audit output, if required by the evaluator |

## Capture rules

1. Run the commands on the actual project in Kali Linux.
2. Capture the real screen; do not recreate terminal output or edit results to make a check appear successful.
3. Keep the command and relevant result visible and readable.
4. Do not expose real passwords, tokens, API keys, private account details, or unrelated personal information.
5. If a command fails, preserve the honest result and resolve the issue before claiming it passed.
6. Use PNG or JPG and keep the original capture when possible.

## Current status

No execution screenshots are included by this guide. The screenshots must be captured from the user's local machine; this placeholder is not proof that the application or checks were run.

## Local capture commands

From the project root, run the application and tests separately so each result can be captured clearly:

```bash
python main.py
python -m pytest -v
```

For additional checks, if the tools are installed:

```bash
python -m compileall -q main.py modules tests
bandit -r main.py modules -ll
pip-audit
```
