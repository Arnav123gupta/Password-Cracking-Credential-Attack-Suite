# PCCAS — Final Submission Checklist

Use this checklist before handing in the project. Mark an item complete only after checking the actual file or output.

## A. Source code and repository
- [ ] Confirm the repository opens and the default branch is `main`.
- [ ] Confirm the correct repository URL is used in the report and presentation.
- [ ] Confirm all expected Python modules and test files are present.
- [ ] Confirm no real credentials, tokens, API keys, or private data are committed.
- [ ] Confirm generated reports contain synthetic demonstration data only.

## B. Local execution evidence
- [ ] Run `python main.py` on the local Kali environment.
- [ ] Confirm the program reaches its completion message without an error.
- [ ] Capture the actual terminal output as `evidence/screenshots/01-main-execution.png`.
- [ ] Confirm the JSON report is generated and capture it.
- [ ] Confirm the TXT report is generated and capture it.
- [ ] Run `python -m pytest -v` and capture the current result.
- [ ] Run compile, Bandit, and pip-audit checks if they are required; capture the actual results.
- [ ] Do not substitute old output, mock screenshots, or recreated terminal text for current evidence.

## C. Documentation
- [ ] Review `README.md`.
- [ ] Review `docs/PROJECT_DOCUMENTATION.md`.
- [ ] Review `docs/FLOWCHART.md`.
- [ ] Review `docs/PRESENTATION_OUTLINE.md`.
- [ ] Review `evidence/README.md`.
- [ ] Check presenter name, course, institution, and submission date in the final report and slides.

## D. Final deliverables
- [ ] Prepare the final project report in the format required by the evaluator.
- [ ] Export a PDF copy if PDF is required.
- [ ] Prepare the presentation using genuine application screenshots.
- [ ] Check slide readability and spelling.
- [ ] Open each final file once to verify that it is not corrupt.
- [ ] Confirm the submission portal accepts the required file types and sizes.

## E. Honest scope statement

PCCAS is an educational, simulation-only project. It uses synthetic examples and mock records. It does not read real credential stores, crack real hashes, guess passwords against accounts, or send authentication attempts.

## Submission decision

The project is ready to submit only after all mandatory evaluator requirements are met and all required local evidence and final files have been checked. A GitHub documentation commit alone does not prove that local execution screenshots, a PDF report, or a presentation have been completed.
