# Shared Templates Library

> Document templates ที่ใช้ซ้ำได้ — phase ต่างๆ ดึงไป customize

---

## 📂 Active Templates (v0.2.3+ · 10 templates)

| Template | Format | Used in |
|---|---|---|
| [`inventory.yaml.tmpl`](inventory.yaml.tmpl) | YAML | Phase 1.1.1 RAW Intake (declares mode matrix per v0.2.2) |
| [`sections.yaml.tmpl`](sections.yaml.tmpl) | YAML | Phase 1.1.2 Section Parse (S01-S20 taxonomy) |
| [`RTM.yaml.tmpl`](RTM.yaml.tmpl) | YAML | Phase 1.2 RTM v1.0 (REQ → test → owner) |
| [`deliverable-diff.yaml.tmpl`](deliverable-diff.yaml.tmpl) | YAML | Phase 1.1.2.5 Deliverable Reconciliation |
| [`clarification-queue.md.tmpl`](clarification-queue.md.tmpl) | Markdown | Phase 1.1.x (blocker → buyer/PM) |
| [`MOM.md.tmpl`](MOM.md.tmpl) | Markdown | Cross-phase (any formal meeting) |
| [`RAID-log.md.tmpl`](RAID-log.md.tmpl) | Markdown | Cross-phase 2-5 (Risk · Assumption · Issue · Dependency) |
| [`decision-log.md.tmpl`](decision-log.md.tmpl) | Markdown | Cross-phase 1-5 (decision + rationale + reversibility) |
| [`status-report.md.tmpl`](status-report.md.tmpl) | Markdown | Cross-phase 3-5 (weekly/steerco) |
| [`provenance.md.tmpl`](provenance.md.tmpl) | Markdown | Cross-phase · companion sidecar `.provenance.md` ต่อ deliverable (audit trail · CB-04) |
| `generate-section-md.sh` (in `../scripts/`) | shell | Phase 1.1.2 helper · auto-generate section markdown |

> **Note:** Templates are `.tmpl` extension by convention — rename to `<artifact>.<ext>` after copying. PMBOK7-aligned (no formal FSD/SOW templates — those follow customer/legal format per engagement).

---

## 🇹🇭 Thai Gov-Specific Variants

| Template | Why gov-specific |
|---|---|
| **TOR (ขอบเขตงาน)** | Format ตาม e-GP + ระเบียบกระทรวงการคลัง |
| **บันทึกข้อความ** | Format หนังสือราชการ |
| **หนังสือเชิญประชุม** | Format ราชการ |
| **คำสั่งแต่งตั้งคณะกรรมการ** | กรณีต้องตั้งกรรมการตรวจรับ |
| **รายงานผลการตรวจรับ** | Format ราชการ |

---

## 📝 Template File Header (standard)

ทุก template ต้องมี header:

```
TEMPLATE: <name>
VERSION: vX.Y
LAST UPDATED: YYYY-MM-DD
USED IN: Phase N.M / Cross-phase
RELATED PROMPT: ../prompts/<name>.md
CHECKLIST: ../checklists/<name>.md
---
[template content]
```

---

## 🚧 Status

**v0.2.3 (2026-05-16) — Fully populated** · 10 templates + 1 helper script in place. Roadmap: more variants (xlsx/docx) added on-demand per engagement format requirements.
