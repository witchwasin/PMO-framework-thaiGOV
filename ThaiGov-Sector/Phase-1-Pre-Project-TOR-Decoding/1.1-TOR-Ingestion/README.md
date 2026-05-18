# 1.1 TOR Ingestion

> **Mission:** ถอด TOR ออกเป็น structured data ที่ AI + human ใช้ต่อได้

---

## 🎯 What & When

- **Trigger:** ได้ TOR / RFP / draft ข้อกำหนดการจ้าง
- **Owner:** PM + AI agent (TOR Parser)
- **Effort:** 2-5 วัน (ขึ้นกับขนาด TOR)

## 📥 Inputs

- TOR document (PDF / DOCX)
- Annex / appendix ทั้งหมด
- Reference documents (existing system, EA diagrams)
- Contact list ฝั่งหน่วยงาน

## 📤 Outputs

- `tor-extracted.yaml` — structured TOR data
- `tor-sections.md` — section-by-section breakdown
- `ambiguity-log.xlsx` — flagged ambiguous items
- `clarification-questions.md` — official Q to send

## 🧬 Method Used

- **Primary:** Stealth Discovery (parallel — pre-RFP intel)
- **Secondary:** Visitor Undercover Audit (ถ้า scope รวม legacy system)

## 🤖 AI Augmentation

- TOR Parser (RAG)
- Section Extractor
- Ambiguity Finder
- Clarification Question Generator
- Glossary Auto-extractor

→ Prompts ที่จะใช้ → [`../../_shared/prompts/`](../../_shared/prompts/) (TOR Analysis category)

## ✅ Sub-tasks (detailed)

1. **1.1.1 RAW Intake** — Receive + classify TOR documents (PDF/DOCX, primary/annex)
2. **1.1.2 Section Extraction** — Parse TOR เป็น sections (intro, scope, deliverable, criteria, penalty, ฯลฯ)
3. **1.1.3 Requirement Tokenization** — แต่ละ section → individual requirement statements (with ID)
4. **1.1.4 Ambiguity Detection** — AI scan + human review สำหรับ vague/conflicting items
5. **1.1.5 Glossary Extraction** — Thai gov terms + acronyms specific to this TOR
5.5. **1.1.5.5 Tech Assumption Extraction** 🆕 v1.4.0 — **SA-owned** deep TOR tech reading · 6-category structured extraction · feeds Phase 2 WBS + Tech Lead Interface Boundary #1 · per D-PCC08
6. **1.1.6 Stakeholder Map** — จาก TOR (committee, signatory) + Stealth Discovery (informal)
7. **1.1.7 Clarification Q&A Drafting** — formal questions ส่งฝั่งหน่วยงาน
8. **1.1.8 Briefing Pack for Team** — synthesize เป็น 1-page summary ทีมเข้าใจใน 15 นาที
9. **1.1.9 Tech Scale Scan** 🆕 v1.3.0 (optional · SA-owned since v1.3.1) — 10-signal severity scoring · X-Large verdict logic · feeds 1.1.5.5 + WBS infra checklist

## 🎯 Exit Criteria

- ทุก section parse แล้ว
- ทุก requirement มี unique ID
- Ambiguity log ครบ + ส่ง clarification แล้ว
- Briefing pack distributed to team
- Glossary added to `../../GLOSSARY.md`

## ⚠️ Anti-patterns

- ❌ Skip glossary — ทีมจะ misinterpret ตลอดโปรเจค
- ❌ Trust AI extraction without human verification — gov TOR มี nuance ที่ AI พลาด
- ❌ Send clarification ทีละข้อ — bundle เป็น batch (กฎหมายมี response window)

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
