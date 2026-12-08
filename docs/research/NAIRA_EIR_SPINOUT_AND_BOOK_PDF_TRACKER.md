# NAIRA EIR Simulator — Commercial Spin-out and Book Delivery

**Owner:** NAIRA Studio  
**Product working name:** NAIRA EIR Simulator  
**Target repository:** `NAIRA-TEAM/NAIRA-EIR-SIMULATOR` (to be created)  
**Origin project:** ESPAÑA 2045 — EIR technical programme  
**Status:** Product definition and repository bootstrap specification; standalone repository creation is pending GitHub repository-creation permission.

## 1. Product intent

Turn the EIR engineering work into an independent commercial software product. The book remains the strategic and conceptual publication; the simulator becomes a separately versioned tool that can be demonstrated, licensed, deployed and maintained by NAIRA Studio.

The simulator is a decision-support and pre-feasibility screening tool. It is not a substitute for certified engineering design, regulatory approval, grid studies, process guarantees or EPC quotations.

## 2. Initial product

### MVP capabilities
- Scenario workspace with versioned assumptions.
- Three templates: coastal, inland and industrial EIR.
- Hourly energy dispatch (8760/8784 hours).
- Water and hydrogen inventory balances.
- Grid-connected and islanded operating modes.
- Renewable generation, RO, electrolysis and BESS modules.
- Explicit served/unserved loads, curtailment and inventory traces.
- Scenario comparison and exportable reports.
- Economic model: CAPEX, OPEX, energy purchases/sales, revenue, NPV, IRR, payback and sensitivity, with all assumptions visible.

### Product principles
1. Deterministic physics engine separated from the UI.
2. Every result traceable to inputs, units, version and source.
3. No production or delivery without physical energy/material availability.
4. Distinguish measured data, user inputs, estimates and illustrative defaults.
5. No claims of bankability or engineering certification.
6. Local-first operation and exportable project data.

## 3. Proposed technical architecture

- Python 3.12+
- Core engine: typed domain models and deterministic dispatch functions.
- Validation: Pydantic or equivalent strict schemas.
- Data: Pandas/NumPy; CSV import with timestamp, timezone, gap, duplicate, NaN and unit validation.
- UI: Streamlit MVP, kept outside the core engine.
- Persistence: SQLite for local projects and scenario history.
- API: FastAPI only when multi-user or integration requirements justify it.
- Charts: Plotly.
- Tests: standard-library unittest or project-pinned test dependencies; physics invariants and regression fixtures.
- Packaging: pyproject.toml, lock file, Docker optional, reproducible example datasets.

## 4. Repository layout

```text
NAIRA-EIR-SIMULATOR/
├── README.md
├── LICENSE
├── pyproject.toml
├── .gitignore
├── .github/workflows/ci.yml
├── docs/
│   ├── PRODUCT_BRIEF.md
│   ├── ARCHITECTURE.md
│   ├── PHYSICS_AND_ASSUMPTIONS.md
│   ├── DATA_DICTIONARY.md
│   ├── VALIDATION_PROTOCOL.md
│   ├── COMMERCIAL_MODEL.md
│   └── ROADMAP.md
├── src/naira_eir/
│   ├── domain/
│   ├── engine/
│   ├── profiles/
│   ├── economics/
│   ├── reporting/
│   └── application/
├── app/
│   └── streamlit/
├── examples/
│   ├── coastal/
│   ├── inland/
│   └── industrial/
├── tests/
│   ├── unit/
│   ├── invariants/
│   ├── regression/
│   └── fixtures/
└── scripts/
```

## 5. Relationship with ESPAÑA 2045

The book repository remains the source of the national strategy, EIR concept, research rationale, reference assumptions and editorial material. The product repository owns executable software, its data contracts, release history and commercial documentation.

The repositories should cross-reference each other, not share a mutable codebase. Any technical value reused from the book must retain provenance and be revalidated in the simulator.

## 6. Commercial path for NAIRA Studio

### Customer groups
- Municipal and regional water/energy planners.
- Industrial operators and industrial parks.
- Engineering and consulting firms.
- Renewable, storage, desalination and hydrogen project developers.
- Research institutions and technical education.

### Initial offers
1. **Demonstration edition:** sample scenarios, restricted export and transparent illustrative data.
2. **Professional desktop licence:** editable projects, CSV profiles, comparisons and reports.
3. **Consultancy/project package:** scenario configuration, technical review and custom report.
4. **Enterprise deployment:** private installation, user roles, audit trail and integrations (later phase).

Pricing must follow customer discovery and cost-to-serve analysis. Do not publish invented price points or promise engineering certification.

### Commercial validation
- Interview at least 5 target users across 2–3 customer segments.
- Test the three archetypes against a documented real-world use case.
- Measure time-to-first-scenario, model transparency, reproducibility and willingness to pay.
- Secure at least one paid pilot before investing in multi-tenant SaaS.

## 7. Engineering gates

### Gate 0 — Extraction
- Create standalone GitHub repository under NAIRA-TEAM.
- Transfer only reusable EIR engine components after license/provenance review.
- Preserve ESPAÑA 2045 history and do not rewrite its main branch.

### Gate 1 — Physics correctness
- Reconcile hourly electrical balance.
- Track generation, grid import, BESS charge/discharge, losses, curtailment and unserved loads.
- Water and H2 inventories remain within usable capacities.
- Production requires energy, feedstock and available capacity.
- Validate time series, leap years, timezone and missing intervals.
- Run deterministic tests for outages, exhausted/full stores, equipment availability and partial supply.

### Gate 2 — MVP
- Three templates.
- Scenario save/load.
- Hourly charts and balance tables.
- Comparison and JSON/CSV/PDF export.
- Clearly labelled illustrative defaults.

### Gate 3 — Economics
- CAPEX/OPEX breakdown with estimate class and source.
- Discounted cash flow, NPV, IRR, payback and sensitivity.
- No double counting of energy, water or by-product revenues.
- Financing assumptions separated from project operating economics.

### Gate 4 — Commercial pilot
- Demo dataset and guided workflow.
- Customer feedback and pilot evidence.
- Licensing, support and deployment model.
- Security, backup and data export review.

## 8. Book PDF workstream — must remain active

The ESPAÑA 2045 book is a parallel deliverable, not superseded by the software spin-out.

Known state from the previous review:
- The inherited PDF is approximately 45 pages.
- It contains older technical claims and sources are not fully embedded.
- Cover/spine dimensions need recalculation against the final page count and print specification.
- It is not approved for print.

Required work:
1. Regenerate the interior from the consolidated 6-part / 30-section manuscript, not from the legacy PDF.
2. Reconcile all EIR technical claims with the validated model and clearly label preliminary estimates.
3. Audit references, links, citations, image rights, captions and image resolution.
4. Validate trim size, bleed, safe margins, fonts, embedded assets, page numbering and PDF metadata.
5. Recalculate cover, spine and back cover after final page count and paper stock are known.
6. Run PDF structural and visual preflight; inspect representative pages and all image-heavy pages.
7. Produce a new print PDF and a separate screen PDF, with checksums and a release manifest.
8. Keep the legacy PDF archived for comparison; never overwrite it as if it were the new edition.

## 9. Immediate backlog

- [ ] Create GitHub repository `NAIRA-TEAM/NAIRA-EIR-SIMULATOR`.
- [ ] Bootstrap the repository layout and CI.
- [ ] Port and repair the hourly simulator with tests.
- [ ] Implement physical modules and archetype configurations.
- [ ] Implement the scenario UI and comparison.
- [ ] Add economic cash-flow engine and sensitivity analysis.
- [ ] Validate the book's EIR chapter against the engine outputs.
- [ ] Regenerate and preflight the book PDFs.
- [ ] Prepare a NAIRA Studio product demo and pilot brief.

## 10. Repository creation note

The connected GitHub capability available during this task can read repositories and create files, branches, commits and pull requests, but does not expose the GitHub `POST /user/repos` or `POST /orgs/{org}/repos` operation. Therefore this document does not claim that the standalone repository has already been created. Once the empty repository exists, this specification is the bootstrap contract for its first commit.
