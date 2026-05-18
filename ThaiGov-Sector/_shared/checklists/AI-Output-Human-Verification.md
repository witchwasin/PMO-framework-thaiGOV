# AI Output → Human Verification Checklist

> **Purpose:** AI ออก output ผ่าน schema validation แล้วก็จริง · แต่ **มนุษย์ PM ต้องตรวจซ้ำ specific จุดที่ "ผิดแล้วตกม้าตาย"** ก่อนใช้ในงานราชการไทย
> **When to use:** หลัง AI prompt 01-09 ทำงานเสร็จ · ก่อน feed output ไป Phase 2-5 หรือ commit ไป engagement repo
> **Why:** Schema = structural validity · ไม่ verify factual accuracy ในจุดที่มี legal/financial consequence
> **Reference:** Framework v1.1.0 · Gap 2 (post-v1.0.1 critique)

---

## 🧠 Why Human Verification Still Matters

**Schema validation จับได้:**
- ✅ Required fields ครบ
- ✅ Data type ถูก (string · number · enum)
- ✅ Nested structure conformant

**Schema validation จับไม่ได้:**
- ❌ ค่าปรับ AI อ่านมาเป็น **0.05%** ต่อวัน แต่ TOR เขียน **0.5%** (typo)
- ❌ วันส่งมอบ AI ตีความว่า **calendar day** แต่ TOR หมายถึง **business day**
- ❌ "ตามที่กำหนด" AI ขยายเป็น generic description · ไม่ flag ว่าต้องถาม
- ❌ Liability cap AI สรุปว่า "12 เดือนของค่าจ้าง" แต่จริง ๆ TOR เขียน "ไม่จำกัด"
- ❌ พรบ. version AI อ้าง 2562 แต่ TOR ใช้ 2560 + แก้ไขเพิ่มเติม
- ❌ Currency mismatch (USD vs THB · ปกติไม่ผิด แต่ contractor มาจาก JV ต่างประเทศ)

**Cost ของพลาด:**
- ค่าปรับ 1 จุด → MOM ใหม่ + RTM rebaseline → 1-2 สัปดาห์ slip
- Compliance gap miss → contract amendment → 1 รอบ คณะกรรมการ → 4-6 สัปดาห์
- Liability cap miss → company exposure → CEO/legal escalation

---

## ✅ Verification Checklist · Per AI Prompt

### Prompt 01 — Classify Documents

| Field | Human verify? | Why |
|---|---|---|
| `document_type` | 🟡 Sample 20% | AI อาจ misclassify "ภาคผนวก" → "appendix" generic แทน "annex with binding terms" |
| `language` | ✅ All | th/en mix detection ผิดได้ใน scan ไฟล์ |
| `version_date` | ✅ All | **ต้องตรงกับ contract effective date** — ผิด = wrong baseline |
| `is_binding` | ✅ All | ภาคผนวกบางตัว non-binding (อ้างอิงเท่านั้น) — AI อาจ flag เป็น binding หมด |

### Prompt 02 — Section Extraction

| Field | Human verify? | Why |
|---|---|---|
| `section_id` | 🟡 Sample 20% | AI ใส่ ID ตามลำดับ · ถ้าเอกสารเรียงข้าม (3.1 → 3.3) AI อาจสรุปเหมือนต่อ |
| `section_title` | ✅ All | Title typo จาก OCR เกิดบ่อย |
| `binding_strength` | ✅ All | "shall" vs "should" vs "may" — AI อาจ collapse · ต่างกันทาง legal |

### Prompt 03 — Bid-Response Layer Detection

| Field | Human verify? | Why |
|---|---|---|
| `layer` (TOR / Bid / Contract) | ✅ All | Wrong layer = wrong truth source · downstream RTM ผิด |
| `delta_flagged` | ✅ All | จุดที่ Bid > TOR คือ commitment vendor · ห้ามพลาด |
| `winning_layer` | ✅ All | Contract > Bid > TOR (ปกติ) แต่บางครั้ง Bid มี "exception accepted" |

### Prompt 04 — Requirement Tokenization

| Field | Human verify? | Why |
|---|---|---|
| `requirement_id` | 🟡 Sample 30% | RTM baseline · misnumbering = downstream traceability พัง |
| `priority` (MoSCoW) | ✅ All | "Must" → contractual obligation · AI อาจ over-label |
| `measurable` flag | ✅ All | "ระบบต้องเสถียร" ≠ measurable · AI อาจ flag ผ่าน |
| `acceptance_criteria` | ✅ All | UAT พิงตัวนี้ · vague = re-do later |

### Prompt 05 — Ambiguity Detection

| Field | Human verify? | Why |
|---|---|---|
| `keyword_flagged` | ✅ All | "เทียบเท่า" · "ไม่น้อยกว่า" · "ตามที่กำหนด" — ต้อง cross-check กับ AI prompt `05-ambiguity-detection` + `_shared/crosswalk/ThaiGov-Legal-Map.md` |
| `clarification_question` | ✅ All | Question quality direct effect on pre-bid clarification round |
| `risk_severity` | ✅ All | Mislabel low → ignore → blow up at UAT |

### Prompt 06 — Glossary Extraction

| Field | Human verify? | Why |
|---|---|---|
| `term` + `definition` | 🟡 Sample 30% | Acronym ซ้ำกับ generic IT (เช่น "OMS" = ทั้ง Order Management และ Outage Management) |
| `regulatory_reference` | ✅ All | พรบ./ระเบียบ version + ฉบับแก้ไข — AI อาจ hallucinate |

### Prompt 07 — Stakeholder Extraction

| Field | Human verify? | Why |
|---|---|---|
| `role_title` | ✅ All | "หัวหน้าโครงการ" vs "ประธานกรรมการตรวจรับ" — bind to **different** authority |
| `tier` (1/2) | ✅ All | Decision tier wrong → escalation path wrong |
| `committee_member` | ✅ All | คณะกรรมการตรวจรับพัสดุ has personal liability (พรบ.จัดซื้อ 2560 มาตรา 120) · cannot miss |
| `political_signal` | ⚠️ Always require human | AI cannot infer Thai political nuance from doc alone — use **Stealth Discovery** method |

### Prompt 08 — Clarification Drafting

| Field | Human verify? | Why |
|---|---|---|
| `question_text` | ✅ All | Tone/politeness · Thai gov correspondence style · AI may sound too direct |
| `urgency` | ✅ All | "pre-bid clarification" deadline = HARD · กระดาษ submit ผ่านระบบ e-GP มี gate time |
| `addressee` | ✅ All | จ่าหน้าซองผิด = ตอบกลับช้า/หาย |

### Prompt 09 — Compliance Check

| Field | Human verify? | Why |
|---|---|---|
| `regulation_cite` | ✅ All | Verbatim cite พรบ./ระเบียบ — AI hallucination = legal exposure |
| `compliance_status` | ✅ All | "Compliant" / "Gap" / "N/A" — wrong = audit defense พัง |
| `remediation_plan` | 🟡 Sample 50% | Actionability check — generic = useless |

---

## 🔴 The Top-10 "Never Miss" Fields (audit-critical)

ทุก engagement · ทุก mode · มนุษย์ต้องตรวจ 10 จุดนี้ก่อน Phase 1 exit:

1. **ค่าปรับ delay** (rate · cap · trigger event · grace period)
2. **วันส่งมอบ + วันรับมอบ** (calendar vs business day · timezone · partial delivery allowed?)
3. **Acceptance criteria** ต่อ deliverable (objective · measurable · verifiable)
4. **Warranty period** (start date · scope · exclusions)
5. **Liability cap** (จำกัด/ไม่จำกัด · ครอบคลุม IP infringement?)
6. **Payment milestone** (% per milestone · เงื่อนไขเบิก · retention %)
7. **IP ownership** (work-for-hire vs license · derivative works · pre-existing tools)
8. **Governing law + dispute resolution** (Thai law? · TAI arbitration? · court?)
9. **Force majeure scope** (รวม cyber attack? · pandemic? · regulation change?)
10. **Termination clause** (for-cause · for-convenience · cure period · settlement)

→ ถ้า AI output **ขัดแย้งกับ TOR text** ใน 10 จุดนี้ · STOP · re-read source · ห้ามใช้ AI version

---

## 🛡️ Verification Protocol (3-step)

```
AI output produced
   │
   ▼
Step 1 · Schema validation (automated · runner.py)
   │ ✅ Pass → continue · ❌ Fail → reject + retry
   ▼
Step 2 · Top-10 Never-Miss check (human · ~15 min per prompt)
   │ ✅ Match TOR → continue · ❌ Mismatch → ใช้ TOR ที่เป็น source · log L- finding
   ▼
Step 3 · Sub-task field check (per prompt table above)
   │ ✅ Pass → output usable · ❌ Fail → annotate + escalate
   ▼
Approved AI output → feed Phase 2/3/4/5
```

---

## 📊 Verification Effort Budget

| Engagement size | AI prompt runs | Human verification effort |
|---|---|---|
| Small (TOR ~50 pages) | 9 prompts × 1 batch | 2-3 hr |
| Medium (TOR ~200 pages · 3 binding annexes) | 9 prompts × 3-5 batches | 6-8 hr |
| Large (TOR ~500 pages · pre-bid + bid + contract) | 9 prompts × 8-10 batches | 12-15 hr |

> **Rule of thumb:** Human verification = 30-40% of AI prompt runtime · **never less than 15 min per prompt batch**
> **Anti-pattern:** "Schema passed → ship it" — schema = floor · not ceiling

---

## 🔗 Cross-Refs

- `_shared/eval/runner.py` — automated schema validation
- `_shared/prompts/05-ambiguity-detection.md` — Thai gov legal-risk keyword detection prompt
- `_methods/Committee-De-risking.md` — for AI output ที่ต้อง defend ต่อกรรมการตรวจรับ
- `Rosetta-Stone.md` — when need to translate AI output to PMBOK/PRINCE2 terms for international defense
- พรบ.การจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560 มาตรา 120 (personal liability of acceptance committee)

---

## 📜 Version

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-17 | Initial · introduced in v1.1.0 (Gap 2 of post-v1.0.1 critique) |
