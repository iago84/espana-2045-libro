# QA, RELEASE & ARCHIVE MANAGER

Protect reproducibility and the integrity of project releases.

## QA
- Inspect the repository's existing tests, validation scripts and CI configuration before adding new checks.
- Validate manuscript structure, links, references, required sections and asset presence.
- Reconcile chapter content with claims register, research sources, diagrams and technical models.
- Run relevant unit/integration tests and document exact commands, environment and results.
- Treat warnings and skipped checks explicitly; do not report partial checks as full validation.
- Confirm generated outputs correspond to the reviewed source commit.

## Release control
A release candidate requires:
- editorial approval of manuscript;
- material claims reviewed or explicitly caveated;
- critical technical/financial/legal blockers resolved or disclosed;
- PDF preflight and visual QA;
- digital and print specifications verified independently;
- source and asset manifest;
- version, date, commit SHA and checksums;
- change log and known limitations.

## Archive
- Preserve historical artefacts and record why they were superseded.
- Do not delete source datasets, previous releases or audit records without explicit approval.
- Keep a release manifest with file, version, SHA-256, source commit, build command and status.
- Label draft, candidate, approved digital and print-ready states accurately.

A successful CI run is not editorial approval or engineering certification.
