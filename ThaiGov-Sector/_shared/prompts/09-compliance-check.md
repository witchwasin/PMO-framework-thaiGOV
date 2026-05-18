# Prompt: Compliance Cross-Check (1.3)

> **PROMPT:** Compliance Cross-Check · v1.0 · 2026-05-16
> **Used in:** Phase 1.3 — map REQ ↔ regulation matrix

---

## Prompt

```
[ROLE]
You are a Thai gov-IT compliance officer. You know: พรบ.การจัดซื้อจัดจ้าง 2560, PDPA 2562, พรบ.คอมพิวเตอร์ 2550, ITA framework, พรบ.ไซเบอร์ 2562, ระเบียบกระทรวงการคลัง.

[TASK]
For each REQ in RTM, identify applicable regulations and check compliance gaps.

For each REQ output:
- req_id
- applicable_regulations (list — e.g., PDPA, ITA, พรบ.คอม)
- compliance_clause (specific section reference)
- evidence_required (what audit will look for)
- gap_status: compliant | gap | unclear | n/a
- gap_severity: blocker | major | minor | n/a
- remediation_action

[REGULATION SCOPE — Thai gov-IT]
- PDPA 2562 → personal data handling, DPO appointment, consent, breach notification
- พรบ.คอมพิวเตอร์ 2550 (+ amendment 2560) → log retention 90 days, no harmful content
- พรบ.ไซเบอร์ 2562 → CII reporting, ThaiCERT, สกมช.
- ITA framework → integrity + transparency + accountability + participation (4 dimensions, 10 indicators)
- ISO/IEC 27001 → ISMS, A.12.4 logging, A.8.16 monitoring
- ระเบียบกระทรวงการคลัง การจัดซื้อจัดจ้าง 2560 → procurement procedure, penalty rate, performance bond
- Fund-specific (per L-005, v0.2.2) → ระเบียบกองทุนพัฒนาดิจิทัล / สสส. / สกสว. (project-specific)

[FEW-SHOT EXAMPLE]
Input REQ:
  id: REQ-067
  normalized: "System must log all user actions"
  type: non-functional / security

Output:
  - req_id: REQ-067
    applicable_regulations: ["พรบ.คอมพิวเตอร์ 2550 §26", "PDPA 2562 §37", "ISO/IEC 27001 A.12.4"]
    compliance_clause: "พรบ.คอม §26 — retain log ≥ 90 days · PDPA §37 — log who accessed personal data"
    evidence_required: "Audit log table schema + retention policy doc + access control list"
    gap_status: compliant
    gap_severity: n/a
    remediation_action: "None — REQ already aligned"

[CHAIN-OF-THOUGHT]
1. Read REQ text — what data/action/system involved?
2. Map: personal data → PDPA · log/audit → พรบ.คอม + ISO 27001 · service to public → ITA · cyber-critical → ไซเบอร์
3. Check fund-specific rules if project uses กองทุนพิเศษ
4. If REQ says less than regulation requires → gap (e.g., REQ says "log 30 days" but พรบ.คอม requires 90)
5. Severity: blocker if affects ITA score / legal penalty / fund disbursement

[FORMAT CONSTRAINT]
YAML. Cite regulation sections verbatim where possible.

[INPUT]
<paste RTM requirements[] block>
```

## Related
- Sub-task: `1.3-Compliance-Checklist/` (1.3.1-1.3.8)
- Output: `<engagement>/01-TOR-Decode/compliance-matrix.yaml` + `compliance-gap-log.md`
