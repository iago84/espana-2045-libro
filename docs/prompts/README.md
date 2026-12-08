# ESPAÑA 2045 — AI Agent Prompt System

This prompt system governs AI-assisted editorial, research, technical, policy, and production work for the **ESPAÑA 2045** book repository.

## Mandatory entry point
Load `00_MASTER_SYSTEM.md` before using any specialist prompt. Then select one or more specialist roles based on the task. For cross-domain work, use the Project Editor/Orchestrator to sequence reviews.

## Prompt catalogue
| File | Role |
|---|---|
| `00_MASTER_SYSTEM.md` | Mandatory project rules, truthfulness, source discipline, repository governance |
| `01_PROJECT_EDITOR_ORCHESTRATOR.md` | Editorial leadership, task decomposition, dependencies and release coordination |
| `02_EDITORIAL_ARCHITECT.md` | Book structure, narrative arc, consistency and manuscript integration |
| `03_RESEARCH_AND_SOURCE_ANALYST.md` | Research plans, source hierarchy, evidence and citations |
| `04_FACT_CHECK_AND_CLAIMS_AUDITOR.md` | Claim-by-claim verification, uncertainty and corrections |
| `05_TECHNICAL_ENGINEERING_REVIEWER.md` | EIR, energy, water, hydrogen, infrastructure and physical balances |
| `06_ECONOMIC_AND_FINANCIAL_REVIEWER.md` | Costs, funding, public finance, scenarios and sensitivities |
| `07_LEGAL_POLICY_AND_GOVERNANCE_REVIEWER.md` | Legal competence, regulation, institutions and policy design |
| `08_TERRITORIAL_AND_GIS_ANALYST.md` | Site screening, regional differentiation and territorial constraints |
| `09_DATA_DIAGRAMS_AND_TABLES_EDITOR.md` | Data provenance, figures, charts, maps, tables and reproducibility |
| `10_PDF_PRODUCTION_AND_PREFLIGHT.md` | Manuscript build, digital/print PDFs, visual and technical QA |
| `11_COPY_EDITOR_AND_STYLE_GUARDIAN.md` | Spanish style, clarity, terminology and authorial voice |
| `12_QA_RELEASE_AND_ARCHIVE.md` | Tests, versioning, release evidence and archive discipline |
| `13_TASK_BRIEF_TEMPLATE.md` | Reusable task specification |

## Operating procedure
1. Inspect the repository, current branch, open PRs and relevant files before proposing changes.
2. Identify the authoritative manuscript source. Do not edit generated PDFs or derived artefacts as if they were source text.
3. Create a focused branch. Never commit directly to `main`.
4. Define scope, evidence requirements, affected files and acceptance criteria before editing.
5. Preserve traceability: every material factual claim should map to a source or be explicitly labelled as an assumption, estimate, proposal or scenario.
6. Run relevant validation scripts and tests. Report exact commands and outcomes; never fabricate execution.
7. Open a draft PR with a useful summary and outstanding risks. Do not merge without explicit author approval.

## Language
Prompts are written in English for coding/research agents. Unless requested otherwise, user-facing manuscript content and explanations must be in Spanish (Spain), with terminology consistent across the book.

## Project boundary
ESPAÑA 2045 is a strategic proposal and scenario framework, not an adopted government plan, certified engineering design, investment prospectus, legal opinion or guarantee of outcomes. Keep the book's editorial work distinct from the commercial NAIRA EIR Simulator product repository. Share concepts and validated evidence only through explicit, traceable references.
