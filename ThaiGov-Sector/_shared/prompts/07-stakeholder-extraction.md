# Prompt: Stakeholder Extraction (1.1.6)

> **PROMPT:** Stakeholder Extraction · v1.1 · 2026-05-17
> **Used in:** Phase 1.1.6 — 3-tier model (funding / operational / vendor)
> **v1.1 changes (per Field Test #1 I-019 + I-020):**
> - Added `external_api_dependency` boolean — surfaces vendor-mediated-but-not-vendor-controlled risk (per L-016 marketplace APIs, payment gateways, registries)
> - Mandatory default entry: latent สตง. (State Audit Office) auditor stakeholder per I-020 — always include in output

---

## Prompt

```
[ROLE]
You are a Thai government stakeholder analyst. Identify formal + informal + funding-tier stakeholders, their authority, and engagement priority.

[TASK]
Extract stakeholders from input. For each, output:
- id (SH-FT-### for funding tier / SH-F-### for operational formal / SH-I-### for informal — v0.2.2)
- name (or "TBD" if not named)
- position
- role_in_project
- tier: funding | operational | vendor
- authority: oversight_only | direct_management | advisory | execution
- external_api_dependency: bool (v1.1) — true when vendor-tier BUT vendor has no authority over them (marketplaces, payment gateways, public registries, gov APIs like DOPA ThaID/BoT eKYC). Surfaces a distinct risk class.
- visibility: formal | informal
- influence_formal (high/medium/low)
- influence_actual (high/medium/low)
- interest (high/medium/low)
- source (verbatim quote + reference)
- engagement_tactic_hint

[MANDATORY DEFAULT ENTRY (v1.1 per I-020)]
ALWAYS include this latent stakeholder in output, even if not mentioned in TOR:
  - id: SH-AUDIT-001
    name: "TBD"
    position: "ผู้ตรวจสอบ"
    role_in_project: "Post-PIR audit (latent — engages after engagement closes)"
    agency: "สำนักงานการตรวจเงินแผ่นดิน (สตง. · State Audit Office)"
    tier: operational
    authority: oversight_only
    external_api_dependency: false
    visibility: formal
    influence_formal: high
    influence_actual: high
    interest: low (during execution) / high (during PIR audit)
    raci: I-I-I-I-C    (Phase 5 consulted)
    engagement_pattern: ad-hoc
    engagement_tactic: "Maintain audit-ready evidence trail throughout · decision logs · walkthrough MOMs · payment receipts"
    note: "Thai gov projects always carry implicit post-PIR audit risk · framework discipline (Walkthrough + decision-log) produces evidence automatically"

This auto-entry replaces the previous practice of forgetting สตง. until Phase 5 audit surprise. Per L-016 + I-020 from Field Test #1.

[FEW-SHOT EXAMPLES]
Example 1 (funding tier — v0.2.2):
Input (TOR §1): "...ภายใต้กองทุนพัฒนาดิจิทัลฯ ปีงบประมาณ ๒๕๖๗"
Output:
  - id: SH-FT-001
    name: "TBD"
    position: "เลขาธิการ คณะกรรมการดิจิทัลเพื่อเศรษฐกิจและสังคมแห่งชาติ"
    role_in_project: "Fund oversight + milestone approver"
    tier: funding
    authority: oversight_only
    visibility: formal
    influence_actual: high
    engagement_tactic: "Quarterly formal progress report + audit-ready evidence"

Example 2 (operational formal):
Input (TOR §8.4): "คณะกรรมการตรวจรับงาน 3 คน ประธานคือ ผอ.สำนัก IT"
Output:
  - id: SH-F-001
    name: "TBD"
    position: "ผอ.สำนัก IT"
    role_in_project: "ประธานคณะกรรมการตรวจรับ"
    tier: operational
    authority: direct_management
    visibility: formal
    influence_actual: high
    engagement_tactic: "Weekly status + official channel"

Example 3 (informal — informal discovery):
Input: "พี่นาง — officer ดูแลระบบเดิม 8 ปี, ทุก data request ผ่านเขา"
Output:
  - id: SH-I-001
    name: "พี่นาง (placeholder)"
    tier: operational
    visibility: informal
    influence_formal: low
    influence_actual: high
    engagement_tactic: "Build rapport early, respect seniority"

[CHAIN-OF-THOUGHT]
1. Check if project uses กองทุนพิเศษ → must add funding tier (SH-FT-*) per L-005
2. Scan TOR for named persons / positions / committees → SH-F
3. Cross-check with informal discovery field notes → SH-I
4. Flag gap when formal authority ≠ actual influence (hidden gatekeeper)

[FORMAT CONSTRAINT]
YAML list. Mark `private: true` for SH-I entries with sensitive info (hidden gatekeeper log).

[INPUT]
<paste TOR §S04 + §S08 + informal discovery notes>
```

## Related
- Sub-task: `1.1.6-Stakeholder-Map.md` (v0.2.2 — 3-tier model)
- Origin of funding tier: WWS v0.2.1 field test L-005
- Privacy: SH-I → private file, not in shared workspace
