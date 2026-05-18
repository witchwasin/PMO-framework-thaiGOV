# 📚 WWS Framework — Reading Order for New PM

> **For:** PM คนใหม่ที่จะใช้ WWS Framework บริหารโครงการ
> **Goal:** จาก zero → ทำงาน engagement จริงได้ภายใน 3-4 วัน
> **Version:** v1.2.3 (2026-05-18 · aligned with ThaiGov-Sector v1.2.3 · Dual-license Open Core + Onboarding Course v1.1 hardened)

---

## 🚀 TL;DR · 30-second decision

```
มีพื้น PMBOK/PRINCE2?  →  อ่าน Rosetta-Stone.md ก่อน · 5 นาที
เป็น Global PM?         →  อ่าน GUIDEBOOK Part II (Problems) ก่อน · ระวัง 8% cultural gap
เคยทำราชการไทยมาก่อน?    →  ข้าม Origin Story · ไป _methods + checklists ตรงๆ
เพิ่งเริ่มทุกอย่าง?      →  อ่านตามลำดับ Day 1 ข้างล่าง
```

---

## 🎓 Option A · Interactive Course (Recommended · ~3-3.5 hr)

> 🆕 **v1.4.4+** — แทนที่จะอ่าน 5,000+ บรรทัด · เรียนผ่าน 7 lessons (0 · 0.5 · 1-5) interactive แทน · voice humanized (course v1.2.1) + verbal-Q resume (no progress file)

```
/start-onboarding
```

→ Claude นำผ่าน 7 lessons (Setup Gate · Prelude · Phase 1-5 walkthroughs) · ~3-3.5 hr ครบ · เริ่ม session ใหม่ Claude จะถามว่า "เคยเรียนมาก่อนไหม? ถึง Lesson ไหนแล้ว?"

หลัง course · พร้อมเริ่ม real engagement · existing docs (GUIDEBOOK · ONBOARDING · IO-REFERENCE · ฯลฯ) ใช้เปิดเมื่อ need detail

ดูรายละเอียดที่ [`Onboarding-Course/README.md`](Onboarding-Course/README.md)

---

## 🗺 Option C · Operational Step-by-Step (~30-40 นาที · 🆕 v1.4.5)

> สำหรับ PM ที่รับงานราชการครั้งแรก · เน้น "วันนี้ต้องทำอะไรต่อ" มากกว่า framework architecture

```
เปิด: ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md
```

→ Chronological 14 stages จาก Pre-Award ถึง retention release (เดือนที่ 30) ของโปรเจคทั่วไป · ทุก stage ระบุ:

- เมื่อไหร่ทำ (trigger + ระยะเวลา)
- Input ต้องมีอะไรในมือ
- Action ทีละขั้น + meeting agenda template
- Documents ที่ผลิต + naming convention
- Sign-off ที่ต้องเก็บ (ใครเซ็น)
- Common pitfalls
- ระเบียบ/กฎหมายที่อ้างได้ (พ.ร.บ.จัดซื้อ 2560 · PDPA · ITA · สารบรรณ)

\+ 7 Appendices — document naming · communication matrix · 60+ artifacts quick reference · top 20 pitfalls · escalation decision tree · phase exit checklists

ดูรายละเอียดที่ [`ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md`](ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md)

---

## 📚 Option B · Self-Paced Reading (~3 hr)

### 📅 Day 1 · 2-3 ชม. (Essentials — must read ก่อนเริ่มงาน)

| # | ไฟล์ | เวลา | ทำไม |
|---|---|---|---|
| 1 | 📘 [`GUIDEBOOK.md`](GUIDEBOOK.md) | 25-30 นาที | ภาพรวมทั้งระบบ · Why + Problems + Solutions · 5-Phase Executive Summary table หน้าแรก |
| 2 | 📄 [`_summary/v1.2.0-onboarding-course.md`](_summary/v1.2.0-onboarding-course.md) (หรือ build PDF) | 25-30 นาที | สรุปภาษาไทยล่าสุด · เน้น Interactive Onboarding Course · ltd-ai-101 pedagogy |
| 3 | 📋 [`ThaiGov-Sector/ONBOARDING.md`](ThaiGov-Sector/ONBOARDING.md) | 20 นาที | Operational onboarding · Day 1-7 progression · 5-doc read order |
| 4 | 🗺 [`ThaiGov-Sector/IO-REFERENCE.md`](ThaiGov-Sector/IO-REFERENCE.md) | 5 นาที skim | Phase IO + Gantt visualization · เห็น scope ทั้งหมด |
| 5 | 🛠 [`ThaiGov-Sector/_methods/README.md`](ThaiGov-Sector/_methods/) | 15 นาที | 10 methods overview · Visitor Pattern (5 personas) · Tech Lead Interface (10th · v1.3.2) · ทำไมต้องแยก method จาก phase |
| 6 | 📜 [`ThaiGov-Sector/LICENSE.md`](ThaiGov-Sector/LICENSE.md) | 5 นาที | รู้ว่าทำอะไรได้/ไม่ได้ · ห้าม redistribute/rebrand |

**Build PDF (optional · ถ้าอยากอ่าน offline):**
```bash
python3 02-WWSFramework/_summary/build-pdf.py
# → WWS-Framework-v<version>-สรุป.pdf (~700-960 KB · Sarabun font · A4)
```

---

## 📅 Day 2-3 · 2-3 ชม. (Practical — เริ่มได้แล้ว)

| # | ไฟล์ | ทำไม |
|---|---|---|
| 7 | [`HOW-TO-CLONE.md`](HOW-TO-CLONE.md) | Bootstrap engagement ใหม่ · 3 scenarios (ThaiGov / ThaiGeneral / Both) |
| 8 | [`ThaiGov-Sector/GLOSSARY.md`](ThaiGov-Sector/GLOSSARY.md) | ศัพท์ภาษาไทยราชการ + acronyms |
| 9 | [`ThaiGov-Sector/Phase-1-Pre-Project-TOR-Decoding/README.md`](ThaiGov-Sector/Phase-1-Pre-Project-TOR-Decoding/) | Phase แรกที่จะต้องทำจริง |
| 10 | [`_shared/checklists/AI-Output-Human-Verification.md`](ThaiGov-Sector/_shared/checklists/AI-Output-Human-Verification.md) | Top-10 Never-Miss · ใช้หลัง AI ทุกครั้ง |
| 11 | Run smoke test | `python3 ThaiGov-Sector/_shared/eval/runner.py --smoke` · verify env |

---

## 📅 Day 4+ · เรียนรู้ตามจริง (Reference — เปิดเมื่อต้องใช้)

### ตามสถานการณ์ (Decision Tree)

| ถ้าเจอ... | เปิด... |
|---|---|
| TOR ไม่ชัดเจน · stakeholder vague | [`_methods/Stealth-Discovery.md`](ThaiGov-Sector/_methods/Stealth-Discovery.md) + `wws-stakeholder-discovery` skill |
| มีคำ "เทียบเท่า" · "ไม่น้อยกว่า" · "ตามมาตรฐาน" | Skill **`wws-compliance-check`** · scan keyword traps (8 categories) |
| กรรมการตรวจรับลังเล · ไม่กล้าเซ็น | [`_methods/Committee-De-risking.md`](ThaiGov-Sector/_methods/Committee-De-risking.md) ⭐ |
| Vendor บอก "เสร็จแล้ว" แต่ไม่แน่ใจ | [`_methods/Undercover-Audit.md`](ThaiGov-Sector/_methods/Undercover-Audit.md) + [`_methods/50-Reports-Method.md`](ThaiGov-Sector/_methods/50-Reports-Method.md) |
| Walkthrough ติด · feedback ไม่จบ | [`_methods/Walkthrough-Approval.md`](ThaiGov-Sector/_methods/Walkthrough-Approval.md) + [`_methods/Time-Box-Method.md`](ThaiGov-Sector/_methods/Time-Box-Method.md) |
| Single-owner bottleneck · ทีม block | [`_methods/Black-Box-Initiative.md`](ThaiGov-Sector/_methods/Black-Box-Initiative.md) |
| Phase exit ใกล้ · ต้องตัดสินใจ go/no-go | `wws-phase-exit` skill + [`_shared/checklists/phase-N-exit.md`](ThaiGov-Sector/_shared/checklists/) |
| ต้อง defend ต่อ PMBOK-trained stakeholder | [`Rosetta-Stone.md`](ThaiGov-Sector/Rosetta-Stone.md) · cross-walk PMBOK7/PRINCE2 |
| Hypercare ใกล้จบ · ปิดสัญญา | [`_methods/Hypercare-Gap-Analysis.md`](ThaiGov-Sector/_methods/Hypercare-Gap-Analysis.md) + Phase 5 |

### ถ้ามีพื้น PMBOK / PRINCE2

→ [`ThaiGov-Sector/Rosetta-Stone.md`](ThaiGov-Sector/Rosetta-Stone.md) จะแปล WWS phases เป็น PMBOK process / PRINCE2 stage · **5 นาที skim ก่อน** จะ accelerate การเข้าใจ

### ถ้าเป็น Global PM (no Thai gov context)

> ⚠️ **ต้องระวัง 8% cultural gap ที่ framework แก้ไม่ได้**
>
> Recommend: pair กับ local co-PM Thai **6 เดือนแรก** สำหรับ:
> - Negotiation style
> - Political nuance reading
> - Personal relationship กับ commissioners
>
> Framework structures activities · ไม่ทดแทน local experience

---

## 🎯 Sequence Visualization

```
Day 1 morning           Day 1 afternoon        Day 2-3              Day 4+
─────────────          ──────────────         ─────────            ────────
GUIDEBOOK ──┐                                                       
v1.2.0 PDF ─┼──► ONBOARDING ─► IO-REFERENCE ─► HOW-TO-CLONE ──► [start engagement]
            │       │              │              │                 │
            │   _methods/      Gantt skim     bootstrap         + reference docs
            │   README                        engagement         as needed
            │                                                       │
            └──► LICENSE (5 min)                                    │
                                                                    ▼
                                                          F-/L-/I- continuous
                                                          (capture findings)
```

---

## 🚀 Quick Start Commands (หลังอ่านเสร็จ)

```bash
# 1. Bootstrap engagement ใหม่
/wws init

# 2. ถ้า stakeholder/requirement ยัง vague — Socratic interview ก่อน
/wws stakeholder-discovery

# 3. มี TOR แล้ว — decode 9 sub-tasks
/wws tor

# 4. Scan legal-risk keywords (Thai gov-specific · 8 categories)
/wws compliance-check _engagement/_input/TOR.pdf

# 5. Capture findings ระหว่างทาง (continuous learning loop)
/wws findings F   # Friction (สิ่งที่ขัดข้อง)
/wws findings L   # Learning (สิ่งใหม่ที่เจอ)
/wws findings I   # Improvement (proposal ปรับ framework)

# 6. Phase exit gate (mode-aware checklist)
/wws phase-exit 1

# 7. ก่อน Phase 4 acceptance meeting
/wws method Committee   # เปิด Committee De-risking method

# 8. Adversarial review ก่อน sign-off
/wws pre-handoff-review

# 9. Document decision ที่สำคัญ
/wws decision-log
```

---

## 💡 Reading Tips

### "วิธีคิด" first · "วิธีทำ" later
อ่าน **GUIDEBOOK Part II (Problems)** ก่อน Part III (Solutions) → เข้าใจว่า framework แต่ละชิ้นมีเพื่อแก้ pain อะไร · ไม่ใช่ ceremony for ceremony's sake

### Skim first · deep dive when relevant
Day 1 reading = build mental model · ไม่ใช่ memorize ทุก field/checklist · เมื่อทำงานจริง · referenceไป section ที่ relevant

### Run before reading further
หลัง Day 1 → ลอง `/start-onboarding` (interactive 5-lesson course) หรือ `/wws init` กับ synthetic TOR ใน [`Onboarding-Course/_case-study/`](Onboarding-Course/_case-study/) (Project SLIS · safe to read) · เรียนได้เร็วกว่าอ่าน docs อย่างเดียว 10×

### Don't skip the Mode Matrix
เปิด **GUIDEBOOK Section 10 · Mode Matrix** · ทุก engagement ต้อง declare mode (live+bid / live+audit / historical+audit / historical+learning) → flow Phase 2-5 ต่างกัน

---

## 🗂 Document Map (อ้างอิงเร็ว)

### Root level (this folder · `02-WWSFramework/`)

| Doc | Type | Audience |
|---|---|---|
| 📘 `GUIDEBOOK.md` | Narrative | Everyone (new team · pitch · commercial) |
| 📘 `HOW-TO-CLONE.md` | Operational | Adopters · bootstrap engagement |
| 📘 `READING-ORDER.md` (this file) | Meta · navigation | New PM · returning team member |
| 📂 `_summary/` | Per-version summary | Thai readers · PDF generation |

### Edition root (`ThaiGov-Sector/` · same structure for `ThaiGeneral-Sector/`)

| Doc | Purpose |
|---|---|
| `VERSION` | Single source of truth (semver) |
| `README.md` | Edition overview + architecture |
| `CHANGELOG.md` | Released version history |
| `ONBOARDING.md` | First-day operational onboarding |
| `IO-REFERENCE.md` | Master flow + 115 sub-task IO table + Gantt |
| `GLOSSARY.md` | Thai gov terms + acronyms |
| `LICENSE.md` | Dual-license router (ThaiGov v1.2.2+) · single-license (ThaiGeneral) |
| `LICENSE-OPEN.md` / `LICENSE-COMMERCIAL.md` / `NOTICE.md` | Per-scope license texts (ThaiGov v1.2.2+) |
| `QUICK-REFERENCE.md` | "WWS in 30 minutes" entry (ThaiGov) |
| `Rosetta-Stone.md` | WWS ↔ PMBOK ↔ PRINCE2 cross-walk |
| `_shared/crosswalk/` | ISO 21502 + Thai law (พ.ร.บ.จัดซื้อ · PDPA · DGA) maps |
| `CONTRIBUTING.md` | How to contribute (DCO sign-off · Open Core scope) |
| `GOVERNANCE.md` | BDFL · decision tiers · succession (Open Core) |
| `CLA.md` | Contributor License Agreement (dual-license grant) |
| `CODE_OF_CONDUCT.md` | Contributor Covenant 2.1 |

### Edition internals

| Folder | Contents |
|---|---|
| `_methods/` | 10 signature methods (cross-phase methodology) |
| `_shared/prompts/` | 14 AI prompts (.md) |
| `_shared/prompts/schemas/` | 14 JSON schemas (Draft 2020-12) |
| `_shared/templates/` | 8-9 templates (RAID · MOM · Status · etc.) |
| `_shared/checklists/` | 7 phase-exit + sub-task + **AI-Output-Human-Verification** |
| `_shared/diagrams/` | 6 swimlane .puml + master flow + README |
| `_shared/eval/` | Eval harness (runner.py · fixtures · expected · providers) |
| `Phase-{1-5}-*/` | Per-phase deep-dive (READMEs · sub-task folders) |

### Skills + Agents (lives in workspace `.claude/`)

| Type | Available |
|---|---|
| **Skills** (11) | wws-init · wws-tor-decode · wws-findings · wws-phase-exit · wws-method-pick · wws-rosetta · wws-fix · wws-stakeholder-discovery · wws-decision-log · wws-pre-handoff-review · **wws-compliance-check** 🆕 v1.1.0 |
| **Agents** (2) | wws-pm-coach (orchestrator) · wws-doctor (health auditor) |
| **Commands** (1) | `/wws <subcommand>` router |

---

## 📜 Version History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-17 | Initial · aligned with ThaiGov-Sector v1.1.0 · post-v1.1.0 release |
| 1.1 | 2026-05-17 | Banner sync to ThaiGov-Sector v1.2.0 + add Option A Interactive Course entry + Onboarding-Course pointers |

---

**ถ้ามีคำถาม:** witchwasin@gmail.com (subject: "WWS Framework Onboarding")
