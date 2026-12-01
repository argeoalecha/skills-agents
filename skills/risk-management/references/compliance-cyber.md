# Legal, Regulatory & Compliance, and Data / Cyber / AI Risk

## Legal, regulatory & compliance

| Risk | Mitigation |
|---|---|
| Missed registration/permit (DTI, BIR, LGU, SEC, PRC, DOLE) | Compliance calendar; owner per obligation; annual review |
| Professional licensing and scope | Verify license status and permitted scope of practice before accepting work; use licensed practitioners where required |
| Labor & contractor classification | Written contracts; proper classification; statutory contributions where applicable |
| Data privacy (RA 10173) | Data inventory; lawful basis; DPO or responsible person; privacy notice; breach response plan; app-level implementation via `/ph-dpa-compliance` |
| IP / licensing | Track software/library licenses; written assignments; avoid unlicensed content |
| Anti-bribery / conflicts | Policy; gifts register; conflict declarations; due diligence on intermediaries |

## Data, cyber & AI systems

| Risk | Mitigation |
|---|---|
| Unauthorized access, credential leakage | MFA; least privilege; secrets manager (never in repos); rotation; audit logs |
| Data loss / ransomware | 3-2-1 backups with restore tests; endpoint protection; patching cadence; segmentation |
| Third-party / SaaS dependence | Vendor review; export path; SLAs; exit plan |
| Database/app security (e.g., Supabase/Postgres) | Row-level security on every table; no service keys on the client; input validation; dependency scanning |
| AI/LLM risks | Prompt injection and data exfiltration (treat tool/web content as untrusted); hallucination → human review for high-stakes output; PII minimization in prompts; model/vendor lock-in; cost runaway → rate and budget limits; evaluation sets and logging |
| Model/analytics validity | Data-quality checks; train/test separation; drift monitoring; documented assumptions and limitations |
