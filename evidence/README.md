# PCCAS Evidence Capture Guide

This folder is reserved for genuine evidence captured from a local run of PCCAS.

## Is evidence required?

Screenshots are **optional for the repository** and are not needed for the Python modules to work. Add them only if the instructor, evaluator, or submission instructions request execution evidence.

No execution screenshots are currently included here. This guide is not proof that the application or checks were run.

## Suggested evidence files (only if requested)

| Suggested filename | What it should show |
|---|---|
| `01-main-execution.png` | Actual terminal run of `python main.py`, including the synthetic-use notice and completion message |
| `02-pytest-results.png` | Current output of `python -m pytest -v` |
| `03-generated-json-report.png` | Actual generated `reports/pccas_report.json` |
| `04-generated-text-report.png` | Actual generated `reports/pccas_report.txt` |
| `05-security-checks.png` | Current compile, Bandit, and pip-audit output, if required |

## Capture rules

1. Run commands on the actual project in Kali Linux.
2. Capture the real screen; do not recreate terminal output or edit results to make a check appear successful.
3. Keep the command and relevant result visible and readable.
4. Do not expose real passwords, tokens, API keys, private account details, or unrelated personal information.
5. If a command fails, preserve the honest result and resolve the issue before claiming it passed.
6. Keep the original PNG or JPG capture where possible.

## Local commands

Run from the project root, separately so each result can be reviewed:

```bash
python main.py
python -m pytest -v
```

Additional checks, if installed and requested:

```bash
python -m compileall -q main.py modules tests
bandit -r main.py modules -ll
pip-audit
```
