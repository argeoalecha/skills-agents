---
name: risk-management
description: >-
  Identify, score and mitigate risks across finance, health & safety, contracting,
  Owner's Technical Advisor (OTA) engagements, upstream oil & gas, project, technical,
  compliance and cyber domains. Produces a risk register (Cause -> Event -> Consequence,
  inherent and residual L x I, controls, strategy, owner, due date, KRI/trigger) led by
  the top 5 risks and decisions needed. Also scopes and packages OTA risk services
  (workshops, register upkeep, Monte Carlo P50/P80 contingency, HAZID/HAZOP/SIL, gate
  reviews). Philippines/SEA default, ISO 31000 process. Triggers on /risk-management,
  "risk assessment", "risk register", "what could go wrong", "hazard identification",
  "HAZID", "JSA", "JHA", "contract risk review", "OTA review", "OTA risk scope",
  "HAZOP/SIL scoping", "mitigation plan", "KRIs", "risk workshop".
---

# Risk Management

Use when the user asks "what could go wrong", for a risk assessment/register, hazard identification (HAZID/JSA), a contract risk review, an Owner's Technical Advisor (OTA) review or OTA risk-service scope, a financial/market risk scan, or mitigation planning for a project, vendor, process, site, or decision.

Default context: Philippines/SEA SMB and engineering projects, PHP currency (format `₱1,234.00`), local regulations first (verify currency of any cited law or standard before relying on it; say so when unverified). Upstream oil & gas defaults to a Malaysian operator environment (see `references/upstream-oil-gas.md`). Adjust if the user states otherwise.

Reference frameworks: ISO 31000 (process), IEC 31010 (techniques), PMBOK risk management (project side), AACE RP 57R-09 (integrated cost and schedule risk analysis).

## Workflow

1. **Scope (1 question max if unclear).** Identify: domain(s), the object being assessed (project, site, contract, business, decision), objective at stake, risk appetite/tolerance, and who owns decisions. If the user gave enough, state assumptions and proceed.
2. **Load domain files.** Read only the reference files that match the request (index below), paths relative to this skill's folder. Multi-domain requests load each matching file; never load all of them by default.
3. **Identify.** Walk the loaded domain checklist(s). Write each risk as **Cause → Event → Consequence** ("Because X, Y may happen, resulting in Z"). Avoid vague entries ("bad weather").
4. **Analyze.** Score Likelihood (L) and Impact (I) on 1–5 using the matrix below. Score **inherent** (no controls) and **residual** (with proposed controls). Use data where the user has it; otherwise label scores as judgment-based. Never invent statistics.
5. **Evaluate.** Rank by score = L × I. Flag anything with Impact 5 (e.g., fatality, insolvency, contract termination) as critical regardless of likelihood.
6. **Treat.** For each risk choose a strategy: **Avoid / Reduce / Transfer / Accept** (+ Exploit/Enhance for opportunities). Write specific mitigations (who does what, by when), not generic advice. For safety hazards apply the hierarchy of controls.
7. **Monitor.** Assign owner, due date, Key Risk Indicator (KRI) with trigger threshold, and review cadence.
8. **Deliver.** Lead with the top 5 risks and the decisions needed; follow with the full register.

## Domain index

| Request involves | Read |
|---|---|
| Cash flow, credit, FX, pricing, tax, fraud, investment risk | `references/finance.md` |
| Worksite hazards, electrical safety, JSA/JHA, permits, emergency prep | `references/health-safety.md` |
| Contract review, procurement, bids, subcontractors, clause risk allocation | `references/contracting.md` |
| Project delivery (schedule, cost, quality) and technical/engineering/operations risk | `references/project-technical.md` |
| Licensing, permits, labor, data privacy, cybersecurity, AI/LLM systems | `references/compliance-cyber.md` |
| OTA engagements: review phases, the OTA's own risks, and scoping/selling OTA risk services | `references/ota.md` |
| Offshore/onshore upstream: HAZOP/SIL, IEC 60079 hazardous areas, operator specs | `references/upstream-oil-gas.md` |

Common combinations: OTA on an oil & gas project → `ota.md` + `upstream-oil-gas.md` (+ `health-safety.md` if site safety is in scope). Contract with payment exposure → `contracting.md` + `finance.md`.

## Handoffs

This skill identifies and ranks risk; it does not run the specialist calculation or give the specialist opinion. Hand off when a risk needs one:

| Need | Hand off to |
|---|---|
| Fault levels, device duty, coordination | `/ee-short-circuit` (multi-bus) or `/ee-load-calc` (single point, sizing) |
| Arc-flash incident energy, arc-rated PPE, labels | `/ee-arc-flash-calc` (needs `/ee-short-circuit` output first) |
| Full electrical engagement routing | `/electrical-engineer` |
| Clause-level legal opinion on a PH contract | `atty-sia-redline` agent via `atty-sia-router` |
| Data-privacy controls in a Next.js/Supabase app | `/ph-dpa-compliance` |
| Software security / production-readiness gate | `/audit` |
| Pricing a standalone risk review or OTA risk scope | `/proposal-comm` + `/proposal-tech` |
| Tracked register as a spreadsheet | `xlsx` skill |

## Scoring matrix

| Score | Likelihood | Impact (use the dimension that applies) |
|---|---|---|
| 1 | Rare (<5%) | Negligible: no injury / <1% budget / no delay |
| 2 | Unlikely (5–20%) | Minor: first aid / 1–3% budget / days of delay |
| 3 | Possible (20–50%) | Moderate: medical treatment, lost time / 3–10% / weeks |
| 4 | Likely (50–80%) | Major: serious injury, regulatory action / 10–25% / months |
| 5 | Almost certain (>80%) | Severe: fatality, insolvency, termination / >25% / project failure |

Rating bands: **1–4 Low** (monitor) · **5–9 Medium** (manage, assign owner) · **10–16 High** (senior attention, action plan) · **17–25 Critical** (stop/escalate, immediate controls).

Adapt thresholds to the user's budget size and appetite; state any change.

## Output format

Risk register table (one per domain if multiple):

| ID | Category | Risk (Cause → Event → Consequence) | L | I | Inherent | Mitigation / Control | Strategy | L′ | I′ | Residual | Owner | Due | KRI / Trigger |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Also include: assumptions, risks not assessed (out of scope), open questions, and a short "Decisions needed" list. If the user will keep or share the register, offer it as a spreadsheet (xlsx) for tracking; the summary stays in the reply.

### Register file location and naming

Every saved register goes in its own project folder under `~/projects-mvp/risk-registers/`:

```
~/projects-mvp/risk-registers/<slug>/<slug>-risk-review.xlsx
```

- `<slug>` is a short kebab-case name for the object assessed (e.g. `independent-gate`, `batangas-solar-bess`, `mall-switchgear-retrofit`). Confirm it with the user if the object's name is not obvious.
- One folder per assessed object. Keep related outputs (proposals, JSA forms, Monte Carlo inputs) in the same folder, prefixed with the same slug.
- Updating an existing register: edit the file in place; do not create a dated copy unless the user asks for a snapshot (`<slug>-risk-review-YYYY-MM-DD.xlsx`).
- `~/projects-mvp` holds confidential client data: never commit or push it.

Quantitative analysis (Monte Carlo on cost/schedule, P50/P80 contingency) only with real input ranges from the user; document every input and assumption and present results as decision support, not guarantees.

## Guardrails

- Lead with the answer; keep the register tight. Prefer specific, assignable actions over generic advice.
- Distinguish facts, assumptions and judgment-based scores. Cite sources for regulations and statistics; if unverified, say "verify current version".
- Do not give personalized investment advice or definitive legal conclusions; do not certify safety. State when a licensed professional (lawyer, PEE/REE, safety practitioner, accountant) must review or sign.
- For fatality-potential hazards, recommend stopping work until controls are verified rather than accepting residual risk by scoring.
- If the user supplies a contract, site description or financials, ground every risk in a specific clause, condition or figure and reference it.
- Treat client documents as confidential; never send their contents to outside services.
- Offer follow-ups at the end only when real: e.g., convert to a tracked spreadsheet, draft JSA/permit forms, or run a quantitative sensitivity analysis.
