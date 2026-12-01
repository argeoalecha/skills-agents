# Upstream Oil & Gas Variant (HAZOP/SIL, IEC 60079, Operator Specs)

Use with `health-safety.md`, `project-technical.md` and `ota.md` for offshore platforms, FPSOs, wellhead/processing facilities and onshore gas plants. Default to a PETRONAS-style environment (operator technical standards, Malaysian regulations) unless the user names another operator or jurisdiction. Operator specifications, project specifications and local law take precedence over the generic guidance below; always verify the applicable revision.

**Identification prompts:** What hydrocarbons and pressures are handled? Is it offshore or onshore, new-build or brownfield (tie-in, hook-up and commissioning)? Which areas are hazardous (zones)? Which safety functions depend on instrumentation (SIS, ESD, F&G)? Who else works on the same installation at the same time (SIMOPS)? What is the production-loss exposure per day of delay?

## 1. Risk studies and where each fits

| Study | Purpose | Typical stage | OTA / reviewer check |
|---|---|---|---|
| HAZID | Early identification of major hazards and concept-level safeguards | Concept / FEED | Hazard register complete; major accident events covered (loss of containment, fire, explosion, dropped objects, ship collision, H2S release); actions tracked to closure |
| HAZOP (IEC 61882) | Node-by-node deviation analysis of P&IDs and operating modes | FEED / detailed design, re-run for changes | Competent facilitator and multidisciplinary team; all nodes and modes (start-up, shutdown, upset) covered; recommendations assigned with owners and closed before start-up |
| LOPA | Semi-quantitative check that independent protection layers are enough for high-consequence scenarios | After HAZOP, to set the target SIL | Initiating event frequencies and IPL credits justified; IPLs actually independent; no double counting |
| SIL determination and verification (IEC 61508 / IEC 61511) | Assign target SIL per safety instrumented function (SIF), then verify the design achieves it | Detailed design | Safety requirements specification (SRS) per SIF; PFDavg, architecture (HFT/SFF), proof-test interval and diagnostics calculated with credible failure data; common-cause factors; response time within process safety time |
| Fire & explosion risk assessment (FERA) / EERA | Size fire and gas detection, passive/active fire protection, blast and escape provisions | Design | Layout vs. consequence modeling; detector coverage mapping; blast-rated structures where needed; escape and muster routes |
| Bow-tie / barrier management | Show hazards, threats, preventive and mitigating barriers and who maintains them | Design and operations | Safety-critical elements (SCEs) identified; performance standards defined; barrier health monitored |
| ALARP demonstration | Show risk reduced as low as reasonably practicable | Design / safety case | Options considered and disproportion arguments documented; not a paperwork exercise |
| Management of Change (MoC) | Control modifications, temporary or permanent | Throughout | Change triggers a reassessment of HAZOP/SIL/area classification as needed |

## 2. Hazard / risk register prompts (upstream-specific)

| Risk | Causes / triggers | Suggested mitigation |
|---|---|---|
| Loss of containment → fire / explosion | Corrosion, erosion, overpressure, flange/seal failure, dropped object, operator error | Integrity management (inspection, corrosion monitoring, RBI); relief and blowdown design verified; ESD and isolation valves tested; leak detection; minimize flanges/small-bore connections; permit-to-work discipline |
| Ignition source in hazardous areas | Wrong equipment protection type, uncertified or damaged Ex equipment, poor cable glanding/installation, unauthorized temporary equipment | Area classification drawings (IEC 60079-10-1 / API RP 505 as specified); Ex equipment register with certificates (IECEx or as required); installation to IEC 60079-14; inspection to IEC 60079-17 (initial, periodic, detailed); competent-person (Ex) training and records; ignition-source control in permits |
| Safety instrumented system failure | Wrong SIL target, poor architecture, bypassed trips, uncalibrated sensors, missed proof tests, software or logic changes without MoC | SIL verification report; SRS; proof-test procedures and schedule; bypass/override control with time limits and management approval; cause-and-effect matrix tested end to end; functional safety assessment; lifecycle management per IEC 61511 |
| Fire & gas detection and protection gaps | Coverage gaps, detector voting errors, inhibits left on, delayed response, water deluge/firewater pump unavailability | Detector mapping and voting logic review; inhibit register; periodic function tests; firewater system performance tests; passive fire protection inspections |
| Power system reliability and electrical protection (offshore/remote) | Gas turbine generator trips, load-shedding failure, black-start inability, protection miscoordination, high fault level, harmonics from VSDs, battery/UPS aging | Power system study (load flow, short-circuit, coordination, transient stability, arc flash); N-1 redundancy; load-shedding test; black-start and emergency generator tests; UPS/battery capacity and maintenance; follow IEC 61892 / IEEE 45 / API RP 14F-14FZ as specified |
| H2S / toxic gas | Sour service, release, inadequate detection or breathing apparatus | Material selection to sour-service requirements; H2S detection and alarms; escape sets and training; wind sock and muster planning; access control |
| Brownfield tie-in, hook-up and commissioning (HUC) | Live-facility interface, incomplete as-built data, undocumented modifications, clashing shutdown scope | Early shutdown planning; verified as-built survey; tie-in isolation plans; SIMOPS matrix and bridging documents; pre-start-up safety review (PSSR) |
| SIMOPS / marine / lifting / helicopter | Crane and lifting over live process, vessel approach, concurrent drilling/construction, dropped objects | SIMOPS procedure; lift plans and exclusion zones; marine logistics plan; dropped-object survey; permit coordination meetings |
| Offshore logistics and personnel | Weather windows, POB limits, medical evacuation distance, fatigue, competency of offshore crews | Weather-window schedule buffers; POB planning; medical evacuation plan; offshore medical and survival training (valid certificates); rotation and hours controls |
| Process control & cyber (OT) | Remote access, USB use, unpatched PLC/DCS, vendor connections | Network segmentation; IEC 62443-aligned controls; controlled vendor access; backups of control logic; incident response plan |
| Environmental / spill | Pipeline or riser failure, produced water, flaring | Spill response plan and equipment; leak detection and ESD; environmental compliance monitoring; flaring minimization |
| Contractor and vendor quality | Non-compliant vendor packages, counterfeit components, weak QA/QC, language/document gaps | Vendor qualification; ITP with hold/witness points; material traceability (MTC); FAT/SAT witnessed; vendor document review (VDR) with comment closure |
| Schedule and cost (production loss) | Late shutdown access, long-lead items (e.g., switchgear, turbines, SIS hardware), weather, scope growth | Long-lead tracker; shutdown readiness reviews; contingency matched to estimate class; early supplier engagement |

## 3. Specification compliance review (operator-spec style)

1. **Hierarchy:** local law and regulations → operator technical standards/specifications and project specifications → international standards (IEC, IEEE, API, ISO, NFPA) → vendor standards. Record the governing revision of each.
2. **Compliance matrix:** requirement → clause → design/vendor response → status (compliant / deviation / not applicable) → evidence.
3. **Deviation and waiver control:** deviations only by written request with technical justification, risk assessment and operator approval; keep a live deviation register; unauthorized deviations are non-conformances.
4. **Typical checks for the electrical and instrumentation (E&I) scope:** hazardous-area classification and Ex equipment selection; cable types and routing; earthing and bonding; lightning and surge protection; switchgear ratings against short-circuit duty and arc containment; motor and VSD specifications; instrumentation loop and SIS segregation; F&G, ESD and PA/GA integration; UPS and emergency power; documentation deliverables.
5. **Regulatory and authority interface (verify current requirements):** Malaysian offshore operations typically involve DOSH requirements under the Occupational Safety and Health Act and the Petroleum (Safety Measures) Act, plus operator procedures and guidelines for upstream activities. For other jurisdictions identify the equivalent regulator and safety case or permit regime.

## 4. Key indicators (KRIs) for upstream work

- Overdue HAZOP/HAZID actions and open high-priority recommendations
- SIF proof tests overdue; active bypasses/inhibits count and age
- SCE performance standard failures and backlog of safety-critical maintenance
- Ex inspection backlog and open Ex defects
- Process safety events (loss of containment tiers) and near misses
- Open NCRs and deviation requests; punch list A items before start-up
- Permit-to-work audits and SIMOPS clashes

**Caveat:** This supports a competent process-safety, E&I or reliability engineer; it does not replace a facilitated HAZOP, a certified functional safety assessment, a hazardous-area classification by a competent person, or the operator's own safety case and approvals. Quote operator standards by their governing document and revision, and confirm access to the current version before relying on it.
