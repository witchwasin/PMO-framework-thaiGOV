# Shared Library

> Reusable assets ที่ phase อื่นๆ ดึงไปใช้ — ไม่ผูกกับ phase ใด phase หนึ่ง

---

## 📂 Structure

| Folder | Content | Status |
|---|---|---|
| [`prompts/`](prompts/) | AI prompt library (9 prompts · curated subset of [R10 ChatGPT Prompt List](../../Research/ChatGPT-Prompt-List.md)) | ✅ v0.3.0 populated |
| [`prompts/schemas/`](prompts/schemas/) | JSON Schema (Draft 2020-12) — 1 schema per prompt | ✅ v0.4.1 populated (9 schemas) |
| [`templates/`](templates/) | Reusable document templates (RAID, Status, MOM, Decision log · 8 templates) | ✅ v0.2.3 populated |
| [`checklists/`](checklists/) | Phase-exit + sub-task verification (6 checklists) | ✅ v0.3.0 populated |
| [`scripts/`](scripts/) | Helper scripts (e.g., `generate-section-md.sh`) | ✅ v0.2.3 |
| [`diagrams/`](diagrams/) | 6 swimlanes + master flow (.puml · 11-rule swimlane compliance) | ✅ v0.4.0 populated |
| [`eval/`](eval/) | Prompt eval harness (provider-agnostic LLM · 3 providers · 9 fixtures + expected) | ✅ v0.5.0 populated |

---

## 🎯 Design Principle

- **Single source of truth** — แต่ละ asset อยู่ที่นี่ที่เดียว
- **Phase references** — phase component README → link มา `_shared/` (ห้าม copy duplicate)
- **Version-controlled** — เปลี่ยน asset → bump version + log ใน CHANGELOG
- **Self-contained** — ทุก template/prompt มี header + usage instruction

---

## 🚧 Status

**v0.5.0 (2026-05-17) — Fully populated** · 7 sub-folders · all assets in place · framework polish-complete
