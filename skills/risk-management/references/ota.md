# Owner's Technical Advisor (OTA) Engagements

OTA = independent engineer retained by the project owner to review design, procurement, construction, testing and handover on the owner's behalf. Two risk views apply: **(1) project risks the OTA must find and flag for the owner**, and **(2) risks to the OTA engagement itself**.

For upstream oil & gas projects also read `upstream-oil-gas.md`. For contract clause risk see `contracting.md`; for site hazards see `health-safety.md`.

**Identification prompts:** What is the owner's objective and risk appetite? Which party (EPC, designer, vendor, operator) carries each risk? Where is the owner exposed to the contractor's own assurance (self-certification, unverified vendor data, undocumented deviations)? What is the OTA's authority (review/comment vs. approve/reject)?

## 1. Project risks to review, by phase

| Phase | What to check (hazard / risk) | Suggested OTA action |
|---|---|---|
| Concept / FEED / design basis | Unclear or unreviewed design basis; wrong load, fault level, redundancy or hazardous-area assumptions; code/standard conflicts (PEC, IEC, IEEE, NFPA, API, owner specs); unrealistic estimate or schedule | Review design basis and code-compliance matrix; independent calculation spot-checks; constructability and operability review; challenge estimate basis and contingency |
| Bid / procurement | Unbalanced or abnormally low bids; non-compliant offers accepted; vendor not qualified; long-lead items missing; commercial deviations hidden in clarifications | Technical bid evaluation matrix; compliance/deviation register; vendor qualification and reference checks; long-lead tracker |
| Contract & scope | Scope gaps and interface gaps between packages; vague performance guarantees; weak acceptance tests; owner-side obligations not defined | Review technical schedules, performance guarantees and test criteria; interface register; recommend clause changes (see `contracting.md`) |
| Detailed design | Design errors, late changes, unapproved deviations, drawing/spec inconsistency, protection and coordination gaps, safety-in-design omissions | Staged document review (comment codes and response tracking); HAZID/HAZOP/SIL participation where applicable; design freeze and change log |
| Manufacturing / FAT | Substandard or counterfeit components, test shortcuts, untraceable materials | Inspection and test plan (ITP) with hold/witness points; FAT witnessing; material certificates and traceability checks |
| Construction / installation | Workmanship defects, deviation from approved design, poor QA records, safety lapses, weather/schedule slippage, interface clashes between trades | Site audits; NCR (non-conformance) tracking to closure; hold-point sign-offs; progress verification against independent schedule check; safety observations raised to owner |
| Testing / commissioning | Incomplete pre-commissioning, protection settings not verified, test records missing, premature energization, SAT waived to meet schedule | Review commissioning plan and procedures; witness critical tests (insulation, relay, loop, performance); readiness-to-energize checklist; punch-list categories (A/B/C) with owners |
| Handover / O&M | Missing as-builts, manuals, spares, training; warranty terms unclear; operator not ready | Handover checklist tied to final payment/retention; document completeness audit; training verification; warranty/defects register |
| Warranty / defects period | Defects surfacing after acceptance; disputes on cause | Defects tracking and root-cause review; pre-expiry inspection |

## 2. Risks to the OTA engagement itself

| Risk | Causes / red flags | Suggested mitigation |
|---|---|---|
| Scope & authority ambiguity | "Review as needed"; unclear whether OTA approves or only advises; expected to be on site continuously without budget | Written scope of services, deliverables, hours/site-visit allowance, review turnaround times, and authority matrix (comment, recommend, approve); change-order process for added scope |
| Professional liability | Owner relies on OTA as if it were the designer or a guarantor; unlimited liability; reliance by third parties (lenders) | Liability cap tied to fee or insurance; state that the OTA's review does not relieve the designer/contractor of responsibility; reliance letters only on agreed terms; professional indemnity insurance |
| Independence & conflict of interest | Prior or concurrent work for the contractor/vendor; success-based fees; owner pressure to soften findings | Written conflict declaration; fixed or time-based fees; reporting line direct to the owner; findings issued in writing and not edited by the contractor |
| Information gaps | Late or incomplete documents, no access to site or vendors, data provided "as-is" | Document-request log with dates; list assumptions and limitations in every report; right to reject review where inputs are incomplete; escalate delays in writing |
| Competence boundaries | Reviewing outside the engineer's discipline or experience; licensing limits on signing/sealing | Declare discipline coverage; subcontract or recommend a specialist for gaps; confirm professional registration and permitted scope before signing or sealing anything |
| Commercial | Slow owner payment, unpaid extension of review cycles, retainer exposure | Milestone or monthly billing; advance payment; defined number of review iterations; stop-review right on non-payment |
| Safety on site | OTA staff exposed to contractor-controlled hazards | Site induction; own PPE and competence evidence; right to stop and withdraw from unsafe work; incident reporting through owner and contractor |
| Reputational / dispute | Findings later contested in claims or arbitration | Maintain evidence trail: dated reports, photos, test records, comment-response logs; neutral, factual language; separate facts from opinions |

## 3. OTA risk-service scope

Risk assessment is a natural extension of the OTA role. The line that matters is whether the OTA owns the work or only facilitates it.

**Core OTA scope (technical and project risk, expected by default):**
- Design and technology: immature technology, under-sized equipment, protection-coordination gaps, code non-compliance
- Interface: EPC ↔ vendor ↔ utility ↔ owner scope gaps (where most real failures start)
- Construction and commissioning: quality defects, schedule slippage, punch-list exposure at acceptance
- Performance: shortfalls against guarantees, and whether LD caps actually cover the owner's loss
- Contract risk allocation: technical review of who carries what (ground conditions, grid delays, force majeure, interfaces)

**Enterprise and general risk (advisory or facilitation only; the owner owns the risks and decisions):**

| Risk area | OTA can do | Stays with specialist / owner |
|---|---|---|
| Commercial / financial | Cost and schedule contingency analysis | Financing structure, investment decisions |
| Legal / contractual | Flag technical exposure in clauses | Legal opinion (counsel) |
| Insurance | Identify insurable technical risks, review CAR/EAR scope | Placement and terms (broker) |
| HSE | HAZID/HAZOP facilitation or participation, oversight audits | Statutory safety accountability (contractor / owner safety officer) |
| Regulatory | Permit and grid-connection risk tracking | Regulatory filings and representations |

**Packaged risk services:**
- Risk workshops: facilitated identification and scoring with owner, EPC and stakeholders
- Risk register: set up and keep current (owner, L × I, controls, KRIs, residual rating), reviewed monthly
- Quantitative risk analysis: Monte Carlo on cost and schedule to set P50/P80 contingency (AACE RP 57R-09)
- Technical safety studies: HAZID, HAZOP, FMEA/FMECA, SIL review (see `upstream-oil-gas.md`)
- Risk-based inspection and maintenance: criticality ranking for O&M, with anomaly detection as an add-on

**Contracting guardrails for risk scope:**
- Name risk as explicit scope with its own deliverables and fee line; otherwise it becomes an open-ended catch-all.
- Put ownership in writing: the OTA identifies, assesses and recommends; the owner accepts, mitigates or transfers. The OTA is not liable for risks the owner chose to accept.
- Exclude legal, insurance and financial opinions, or subcontract them.
- Present quantitative outputs as decision support with inputs and assumptions documented, not as guarantees.

**Positioning:** risk work also sells on its own as a fixed-fee independent risk review at gate milestones (FID, contract award, pre-commissioning). It is an easy entry offer for PH SMB and mid-size owners and often leads to a full OTA engagement. Price it with `/proposal-comm` + `/proposal-tech`.

## 4. Standard OTA outputs (offer on request)

- Design review comment register (ID, document, comment, severity, response, status)
- Deviation and non-conformance (NCR) log
- Inspection and test plan with hold/witness points
- Monthly independent progress and risk report (RAG status, top 5 risks, decisions needed from owner)
- Readiness-to-energize / commissioning checklist
- Punch list and handover completeness checklist

**Caveat:** The OTA advises the owner; it does not replace the designer's, contractor's or licensed professional's responsibility. Confirm that any sign-off or sealed document is made by a duly licensed professional within their permitted scope.
