# PCCAS — Final Submission Checklist

Use this checklist before submitting. Mark an item complete only after checking the actual file or output.

## A. Source code and repository
- [ ] Confirm the repository opens and the default branch is `main`.
- [ ] Confirm the repository URL is correct in the report and presentation.
- [ ] Confirm all expected Python modules, data fixtures, and test files are present.
- [ ] Confirm no real credentials, tokens, API keys, or private data are committed.
- [ ] Confirm generated reports contain synthetic demonstration data only.

## B. Local project verification
- [ ] From the project root, run `python main.py` in the local environment.
- [ ] Confirm the application reaches its completion message without an error.
- [ ] Run `python -m pytest -v` on the exact revision being submitted.
- [ ] If required by the evaluator, run compile, Bandit, and pip-audit checks and record their actual results.
- [ ] Do not describe an earlier verification snapshot as a new run.

## C. Documentation and presentation
- [ ] Review `README.md`.
- [ ] Review `docs/PROJECT_DOCUMENTATION.md`.
- [ ] Review `docs/FLOWCHART.md`.
- [ ] Review `docs/PRESENTATION_OUTLINE.md`.
- [ ] Review `evidence/README.md` for the optional evidence instructions.
- [ ] Add presenter name, course / department, institution, and submission date where required.
- [ ] Check spelling, formatting, page numbering, and slide readability.

## D. Final deliverables
- [ ] Prepare the final report in the format requested by the evaluator.
- [ ] Export a PDF copy if PDF is required.
- [ ] Prepare the presentation from the approved outline.
- [ ] Open every final document and presentation once to check that it is readable and not corrupt.
- [ ] Confirm the submission portal accepts the required file types and sizes.

## E. Evidence — optional unless the evaluator requires it

No execution screenshots are currently included in this repository. The source code and documentation remain usable without screenshots. If the evaluator asks for proof of execution, capture genuine screenshots from the local Kali run and add them under `evidence/screenshots/`.

Never add recreated terminal output, invented test results, or screenshots that imply a command was run when it was not.

## F. Honest project scope

PCCAS is an educational, simulation-only project. It uses synthetic examples and mock records. It does not read real credential stores, crack real hashes, guess passwords against accounts, or send authentication attempts.

## Submission decision

The GitHub repository contains the project source and documentation. Final submission readiness still depends on the evaluator's required formats and any local demonstration or verification they request. A GitHub commit by itself does not create a separate PDF report or PowerPoint file.
