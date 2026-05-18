# Lesson 0.5 · Prelude — ก่อนเข้า Phase 1

> **เวลา:** อ่าน 20-25 นาที + checkpoint
> **จะได้อะไร:** แผนที่ที่ต้องถือไว้ก่อนเดินเข้า 5 phases — รู้จัก scene, cast, และ tool ที่จะใช้
> **ต้องมีอะไรก่อน:** ผ่าน Lesson 0 (Setup Gate) มาแล้ว
> **Hands-on level:** conceptual ส่วนใหญ่ มีอ่าน case-study 1 ไฟล์

---

## 🎬 Scene · เปิดเรื่อง

ลองจินตนาการตามผมหน่อยครับ:

> **วันจันทร์ตอนเช้า** คุณคือ PM ของหน่วยงานรัฐขนาดกลาง ประสบการณ์ 5 ปี ไม่ใช่สาย tech native
>
> **บนโต๊ะคุณ:** TOR หนา 220 หน้า, annex อีก 5 ไฟล์, สัญญามูลค่า 80 ล้านบาท, timeline 18 เดือน — เซ็นไปแล้วเมื่อวานเย็น
>
> **ในห้องประชุม:** vendor consortium 12 คน (lead + sub), ทีมภายในคุณ 4 คน, librarian จาก 220 สาขาทั่วประเทศกำลังรอ และคณะกรรมการตรวจรับอีก 5 ท่านที่จะ sign final acceptance ปลายทาง
>
> **ข้างหน้ายังมี:** 5 phases ของโครงการ ความกลัวของคณะกรรมการ PDPA + ITA + พรบ.จัดซื้อ 2560 ที่ต้องผ่าน vendor commit ที่อาจจะ underestimate ของจริง และขอบเขตงานที่กระจัดกระจาย
>
> **คำถามที่ก้องอยู่ในหัว:** "เริ่มยังไงดี? 18 เดือนข้างหน้าจะรอด หรือชนกำแพง?"

โปรเจคนี้ชื่อ **SLIS — Smart Library Information System** ครับ เป็น engagement สมมติที่คุณจะรับบทเป็น PM ไปด้วยกันจนจบ course ตั้งแต่ Lesson 1 จนถึง Lesson 5 — ให้ทุกบทเรียนต่อเนื่องเป็นเรื่องเดียว ไม่ใช่ example กระจัดกระจาย

> 📖 **ก่อนเริ่มต่อ · อ่านบรีฟโปรเจคก่อน (5 นาที)**
>
> เปิด [`../_case-study/engagement-brief.md`](../_case-study/engagement-brief.md) แล้วอ่านให้จบ ในนั้นจะมี scene เต็มๆ ของโปรเจค รายชื่อ stakeholder ที่เกี่ยวข้อง timeline 18 เดือน และ 5 risk ที่รู้ตั้งแต่ต้น
>
> **STOP — ลองตอบในใจ 4 ข้อนี้ก่อนไปต่อ:**
>
> - Budget เท่าไหร่ และ timeline กี่เดือน?
> - Mode ที่ declared = อะไร? (intake / execution / phase_2_5)
> - Acceptance committee มีกี่ท่าน?
> - Phase 4 (UAT) อยู่ที่เดือนไหน?

ตอบได้ครบ ไปต่อได้เลยครับ ถ้ายังตะกุกตะกัก เปิด brief อ่านอีกรอบไม่เสียเวลาหรอก — คุ้มกว่าไปติดที่ Lesson 1 แน่นอน

> 💡 **เรื่อง ACTION numbering ใน lesson นี้:** ส่วนที่อ่าน case-study ด้านบนเป็น "warm-up reading" ไม่นับเป็น ACTION ครับ ACTION ตัวจริงเริ่มที่ Hands-on section ด้านล่าง (ACTION 1, 2) — แค่ flag ไว้กันสับสน

---

## 🗺 Map · สิ่งที่ต้องรู้ก่อนเข้า Phase 1

WWS Framework คือ "PM toolkit" สำหรับโครงการ IT ของหน่วยงานรัฐไทยครับ ก่อนจะเดินทีละ phase ขอแนะนำ 5 พื้นฐานที่ทุก lesson จะหยิบมาใช้ตลอด:

1. **5-Phase Journey** — แผนที่ทั้งโครงการ
2. **Adoption Sequence** — ลำดับเอามาใช้ที่ "เห็นค่าเร็ว"
3. **10 Signature Methods** — วิธีคิดที่ใช้ข้าม phase
4. **3-Layer (Method / Skill / Sub-task)** — แยกชั้น "วิธีคิด" vs "คำสั่ง" vs "checklist"
5. **Mode Matrix** — 4 หน้าตาที่ engagement จะวิ่ง

อ่าน 5 ส่วนนี้ใช้เวลา 15-20 นาที จบแล้วเข้า Lesson 1 (Phase 1) ได้เลย

---

## 1️⃣ 5-Phase Journey

```
┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
│ Phase 1  │──►│ Phase 2  │──►│ Phase 3  │──►│ Phase 4  │──►│ Phase 5  │
│Pre-Project│  │ Master   │   │Execution │   │  UAT &   │   │ Closure  │
│  & TOR   │   │ Planning │   │Unblocking│   │  GoLive  │   │Hypercare │
└──────────┘   └──────────┘   └──────────┘   └──────────┘   └──────────┘
   ~14 day        ~4-6 wk       ~12-16 wk       ~4-8 wk       ~3-6 mo
```

| # | Phase | Mission (1 บรรทัด) | Output ที่ได้ | Method หลัก |
|---|---|---|---|---|
| **1** | Pre-Project & TOR Decoding | ถอด TOR ระบุจุดที่กำกวม และ map stakeholder ให้เสร็จก่อน build | RTM v1.0, Compliance Checklist, Boundary Matrix | Stealth Discovery, Visitor Pattern |
| **2** | Master Planning | วาง WBS, FSD, System Design และ ADRs baseline | wbs.xlsx, fsd.docx, system-design.md, ADRs | Walkthrough Approval, Time Box |
| **3** | Execution & Unblocking | ฝั่ง vendor build ฝั่ง customer verify และปลดล็อกของที่ติด | Detailed Design Review, Walkthrough MOM, Defect Register | Undercover Audit, Walkthrough |
| **4** | UAT & Go-Live | ทดสอบกับ user, committee accept, แล้ว go-live | UAT script, Evidence Pack 8 docs, acceptance MOM | **Committee De-risking** ⭐ |
| **5** | Closure & Hypercare | Hypercare, เก็บ lessons, ปิดสัญญา | hypercare-gap-report, lessons-learned, framework-feedback | Hypercare Gap Analysis, Undercover Audit |

Lesson 1-5 จะเดินทีละ phase ครับ แต่ละ phase จะถูกซอยเป็น sub-task ที่มี input → action → output → ใครทำ → ส่งต่อให้ใคร

---

## 2️⃣ Adoption Sequence — ข้อนี้สำคัญ

> ⚠️ **Common stuck point** — Junior PM ที่มี PMBOK / PRINCE2 background **ตอบผิด ACTION 2 ข้างล่างเกือบทุกครั้ง** ในรอบแรกครับ
> เพราะ standards สากลสอน phase ลำดับ 1→2→3→4→5 · ลองอ่าน 30 วินาทีก่อนตอบ
>
> **คำใบ้:** "value-velocity > lecture order" · phase ไหนเห็น value เร็วสุด · adopt ก่อน · ไม่ใช่ phase ไหนเรียงเลขก่อน

อย่าเอา WWS ไปใช้ตามลำดับเลข 1 → 2 → 3 → 4 → 5 ครับ จะติดตรง Phase 2-3 ที่หนักที่สุด **ก่อน** เห็น value ที่ Phase 1 ให้

**ลำดับที่แนะนำให้ adopt:**

```
Phase 1 (ง่ายที่สุด · value สูง · AI ช่วยเยอะ)
  ↓
Phase 5 (knowledge capture · friction ต่ำ)
  ↓
Phase 2 (planning · เป็น foundation ของ Phase 3-4)
  ↓
Phase 4 (UAT · acceptance discipline)
  ↓
Phase 3 (signature methods · ทำท้ายสุดเพราะต้องผ่านประสบการณ์)
```

> ⚠️ **ระวังสับสน 2 ลำดับนี้:**
>
> | Sequence | คืออะไร | ลำดับ | ใช้เมื่อไหร่ |
> |---|---|---|---|
> | **Lesson Sequence** (ใน course นี้) | สอน · build mental model | 1 → 2 → 3 → 4 → 5 | ตอนเรียน |
> | **Adoption Sequence** (engagement จริง) | Value-velocity · เลือก phase ที่ adopt ก่อน | 1 → 5 → 2 → 4 → 3 | ตอนเริ่มใช้ framework จริง |
>
> 2 อันนี้ไม่ขัดกันครับ — course เดินตามลำดับเพื่อให้สอนได้ ส่วน engagement จริง adopt แบบไม่เรียงเพื่อให้เห็นผลเร็ว

---

## 3️⃣ 10 Signature Methods (IP ที่ใช้ข้าม phase)

WWS แยกชัดเจนระหว่าง **method** (ใช้ข้าม phase · คือ "วิธีคิด") กับ **sub-task** (ผูกกับ phase · คือ "ทำอะไร") ครับ method นี่แหละคือ IP ที่ทำให้ WWS ต่างจาก framework สากล

### Meta-method (1)

| Method | Pattern |
|---|---|
| **Visitor Pattern** | เปลี่ยน persona ตาม phase (Curious Learner → Co-Designer → QA Sampling → User Proxy → Coach) |

### Operating Cadence (3)

| Method | Purpose |
|---|---|
| **Walkthrough Approval** | พิธีอนุมัติแบบ formal ที่ time-boxed ทุกครั้ง |
| **Time Box** | บีบให้ตัดสินใจด้วย duration คงที่ แล้วปรับ scope ลงแทน |
| **Black Box Initiative** | กัน bottleneck ด้วย sync-only sessions |

### Tactical (6)

| Method | Phase ที่ใช้ | Tagline |
|---|---|---|
| **Stealth Discovery** | 1 | คุยตัวต่อตัวเงียบๆ เพื่อให้ silent veto โผล่ออกมา |
| **Undercover Audit** | 1/3/4 | Verify ground truth โดยไม่ทำให้ target รู้ตัว |
| **50 Reports** | 1-2 | Triangulate จาก data point เล็กๆ 50 จุด |
| **Hypercare Gap Analysis** | 1/5 | ครอบ 5 มิติ (warranty, SLA, spare parts, training, escalation) |
| **Committee De-risking** ⭐ | 4/5 | **ห่อ acceptance ด้วยเกราะกฎหมาย** — ออกแบบมาเฉพาะ พรบ.จัดซื้อ 2560 ของไทย |
| **Tech Lead Interface** 🆕 v1.3.2 | ทุก boundary | Handoff PM↔SA/Tech Lead 4 boundary อย่างมีโครงสร้าง |

Lesson 1-5 จะค่อยๆ tie method แต่ละตัวเข้ากับ phase ที่ใช้ครับ ตอนนี้แค่จำว่า "method = วิธีคิดที่ใช้ข้าม phase" ก็พอ

> 💡 **Crown jewel:** Committee De-risking + Tech Lead Interface — 2 อันนี้คือสิ่งที่ PMBOK สากลไม่มีให้ และจะลงลึกใน Lesson 4

---

## 4️⃣ Method vs Skill vs Sub-task — 3 ชั้นที่ต้องแยก

WWS แบ่งงาน PM ออกเป็น 3 ชั้น โดยให้แต่ละชั้นทำหน้าที่ต่างกันชัดเจน:

| Layer | คืออะไร | ตัวอย่าง | จำได้โดย |
|---|---|---|---|
| **Method** (10 ตัว) | กลยุทธ์ใช้ข้าม phase เรียกว่า "วิธีคิด" | Stealth Discovery, Committee De-risking, Time Box | "วิธีคิด" — แนวทาง |
| **Skill** (11 ตัว, `/wws ...`) | Slash command ที่ AI ช่วยลงมือทำให้ | `/wws tor`, `/wws phase-exit`, `/wws method` | "คำสั่ง" — พิมพ์ใน Claude Code |
| **Sub-task** (~117 ตัว) | Action item ในแต่ละ phase แบบ checklist | 1.1.5 Glossary, 4.3 UAT Script, 2.1.7.5 WBS Tech Review | "checklist" — ทำตามลำดับ |

**ทั้ง 3 ชั้นโยงกันยังไง:**

```
Method (strategy / วิธีคิด)
   ↓ realized ผ่าน
Skill (slash command / คำสั่งที่พิมพ์)
   ↓ ที่ execute
Sub-task (action item / สิ่งที่ลงมือทำ)
```

**ลองกับ SLIS แบบ concrete:**

- **Method:** "ใช้ Stealth Discovery หา silent veto จากคณะกรรมการ 5 ท่าน"
- **Skill:** "พิมพ์ `/wws tor` รัน 9 sub-tasks ของ Phase 1.1 อัตโนมัติ"
- **Sub-task:** "1.1.6 Stakeholder Map · output = stakeholders.yaml"

→ ใน Lesson 3 จะมี scenario ที่ R-005 (TOR keyword traps) ที่คำตอบเป็น **AI prompt `05-ambiguity-detection`** ไม่ใช่ method — เพราะ prompt อยู่ชั้นล่างกว่า รัน automated ได้

> **ทำไมต้องแยก 3 ชั้น?** เพราะ method เป็น IP ที่ไม่เปลี่ยน ส่วน skill เปลี่ยนตาม tooling และ sub-task เปลี่ยนตาม content ของ phase ครับ — แยกชั้นไว้ก่อนแต่ละชั้นจะ evolve ได้อิสระโดยไม่กระทบกัน

---

## 5️⃣ Mode Matrix — 4 หน้าตาที่ engagement จะวิ่ง

ตอนเริ่ม engagement ใหม่ ต้อง declare mode ทุกครั้งครับ เพราะมันกำหนด flow ของ Phase 2-5

| Run Profile | Intake | Execution | Phase 2-5 Scope | ใช้เมื่อไหร่ |
|---|---|---|---|---|
| **Live + Bid** (default) | live | bid | ครบ 13 components ถึง Phase 5 | งานใหม่ที่เป็น pre-bid และ live |
| **Live + Audit** | live | audit | Phase 4-5 ลดลงเป็น verify-only | รับช่วงงานจากเจ้าอื่น หรือ audit current state |
| **Historical + Audit** | historical | audit | Phase 4 ตัดสั้น Phase 5 เก็บเฉพาะ lessons | Post-mortem หรือ M&A DD |
| **Historical + Learning** | historical | learning | **Phase 1 only** + สังเคราะห์ findings | Validate framework หรือฝึก onboard |

**ทำไมต้อง declare?**

เพราะ intake แบบ historical หรือ archive **ไม่สามารถผลิต deliverable ที่ valid สำหรับ Phase 2-5** ได้ครับ — ไม่มีทีมที่ active, ไม่มี telemetry สด ถ้าฝืนรัน Phase 2-5 บน archive จะได้ **synthetic deliverable** ที่ fabricated เลย ไม่ใช่ valid framework run

**Project SLIS ที่เราใช้:** mode = `live + bid` + `phase_2_5_strategy: full` — เดิน 5 phases เต็ม

---

## 6️⃣ WWS ต่างจาก PMBOK / PRINCE2 / Agile ตรงไหน?

> 🚀 **Accelerated path:** ถ้าเป็น PMBOK Sr / PRINCE2 Practitioner · skim section นี้ใน 2 นาทีพอ · กลับมาอ่านละเอียดถ้า Lesson 1 hands-on ติด

Senior PM ถามแน่ครับ: "อีก framework เหรอ? ทำไมไม่ใช้ standards สากล?"

**คำตอบ:** WWS ไม่ใช่ตัวแทนของ PMBOK / PRINCE2 ครับ เป็น **Thai-gov-specific layer** ที่ standards สากลครอบไม่ถึง

### Phase cross-walk (แบบย่อ)

ฉบับเต็มอยู่ที่ [`../../ThaiGov-Sector/Rosetta-Stone.md`](../../ThaiGov-Sector/Rosetta-Stone.md)

| WWS Phase | PMBOK 7 Performance Domain | PRINCE2 Stage | Map ได้ไหม? |
|---|---|---|---|
| **1** Pre-Project & TOR | Stakeholders · Planning · Uncertainty | SU + IP | ✅ |
| **2** Master Planning | Planning · Team | IP (Plan portion) | ✅ |
| **3** Execution & Unblocking | Delivery · Team · Measurement | CS + MP | ✅ |
| **4** UAT & Go-Live | Delivery · Measurement | CS + SB | 🟡 Partial — เรื่องกรรมการตรวจรับของไทยไม่ถูกครอบ |
| **5** Closure & Hypercare | Project Work · Stakeholders | CP | 🟡 Partial — Hypercare warranty ไม่อยู่ใน CP |

### จุดที่ WWS เติม value ให้

| Differentiator | ทำไม PMBOK/PRINCE2 ไม่ครอบ | Lesson ที่ลงลึก |
|---|---|---|
| **Thai gov regulatory grounding** (พรบ.จัดซื้อ 2560, PDPA, e-GP, ITA, สตง.) | สากลไม่ลงลึกกฎหมายไทย | L3 และ L4 |
| **Committee De-risking** (ม.121, ระเบียบฯ ข้อ 175) | PMBOK Stakeholder เป็น generic ไม่ครอบ personal liability | **L4 ⭐** |
| **TOR ambiguity detection** (เทียบเท่า, ไม่น้อยกว่า, 8 หมวดคำ) | PMBOK Collect Req เป็น generic pattern e-bid ไทยไม่อยู่ใน standard | L1 |
| **Bid-Response 3-layer** | เป็น pattern เฉพาะของการประมูล e-bidding ไทย ไม่มีใน framework สากล | L1 |
| **AI augmentation รายหมวด** (prompts 14 ตัว, JSON schemas, eval) | Standards บอกแค่ "use AI" หลวมๆ ไม่มี prompt ที่ production-grade | L1 และ L2 |
| **SA Structural Track** (v1.4.0, SA sub-tasks 4 ตัว, ADR + System Design templates) | PMBOK Team Domain เป็น generic ไม่มี pattern formal สำหรับ handoff PM↔SA | L2 และ L3 |

### จุดที่ WWS ไม่เหมาะใช้

| สถานการณ์ | ใช้อะไรแทน |
|---|---|
| Private SaaS ที่ไม่มี committee และไม่มี procurement act | Scrum + PMBOK 7 ตรงๆ |
| Internal corporate IT (ไม่มี external bid) | Agile + RACI matrix |
| Pure infrastructure ops (ไม่ใช่โครงการ) | ITIL / SRE |
| Multi-national ที่ไม่มี Thai law | PMBOK 7 + local-counsel layer |

---

## 🤔 7 ปัญหาที่ WWS ออกแบบมาแก้

ทุก method/checklist ใน framework ตั้งใจ map กับปัญหาที่เจอจริงในการทำ Thai gov IT ครับ ไม่ใช่ ceremony เพื่อ ceremony:

| # | ปัญหา (Thai gov IT) | WWS แก้ยังไง |
|---|---|---|
| 1 | TOR ambiguity แต่เจอช้า | Phase 1.1 (9 sub-tasks) + Stealth Discovery |
| 2 | Stakeholder politics ที่จับยาก | 2-tier stakeholder + Visitor Pattern + Walkthrough |
| 3 | Compliance gap โผล่ตอนใกล้ส่ง | Phase 1.3 + AI regulation cross-check |
| 4 | คอขวดที่ owner คนเดียว | Black Box Initiative |
| 5 | Vendor บอกอย่าง แต่ ground truth อีกอย่าง | Undercover Audit + 50 Reports |
| 6 | Knowledge หล่นหายระหว่างโปรเจค | Phase 5.2 AI KB + F-/L-/I- |
| 7 | สลับ context หลายโปรเจคไม่ทัน | Clone-per-engagement structure |

---

## 🏗 Hands-on (ลงมือได้แล้ว)

> หมายเหตุ: ผมเริ่มนับ ACTION 1 ที่นี่ครับ — ส่วน "อ่าน case-study" ที่ทำไปต้นเรื่องเป็น warm-up reading ไม่ได้นับเป็น ACTION

### ACTION 1 · ลองวาดบทบาทของตัวเองใน SLIS

ตอบในใจ 4 ข้อนี้:

1. คุณ = PM ของ SLIS · บทบาท formal คืออะไร?
2. Acceptance committee ของ SLIS = ใคร กี่ท่าน?
3. Vendor lead = ใคร?
4. ใครคือ SA (System Analyst) ใน SLIS? (hint: ฝั่ง vendor? ฝั่ง customer? ทั้งคู่?)

<details>
<summary>📋 เฉลย (เปิดดูหลังตอบเสร็จ)</summary>

1. **PM = engagement owner ฝั่ง customer** (กระทรวง X) · "WWS PM = คุณอาร์ม" ตามที่ระบุใน engagement-brief
2. **Acceptance committee = 5 ท่าน** (Tier 2 · กรรมการตรวจรับพัสดุ ทุกท่านมี personal liability ตาม ม.120)
3. **Vendor lead = Vendor Alpha** (เป็น consortium สมมติ)
4. **SA = ทั้งฝั่ง vendor และ customer** · vendor SA ทำ build · customer-side SA ทำ oversight · ตั้งแต่ v1.4.0 มี sub-task 4 ตัวที่ customer-side SA เป็นเจ้าของ (1.1.5.5 Tech Assumption, 2.1.7.5 WBS Tech Review, 2.2.8.5 System Design + ADR, 3.1.1.5 Detailed Design Review)
</details>

### ACTION 2 · เลือก adoption strategy

ถ้า SLIS เป็น engagement **แรก** ที่คุณใช้ WWS · คุณจะ adopt phase ตามลำดับ 1 → 2 → 3 → 4 → 5 ไหม?

<details>
<summary>📋 เฉลย</summary>

**ไม่ควรครับ** ใช้ Adoption Sequence: 1 → 5 → 2 → 4 → 3 ดีกว่า

- Phase 1 first เพราะง่ายที่สุดและ AI ช่วยได้เยอะ จะเห็น value เร็ว
- Phase 5 second เพราะเป็น knowledge capture ที่ friction ต่ำ
- Phase 2, 4, 3 ทยอยตามมา
- **เหตุผล:** ถ้าคนติด Phase 2-3 ที่ content หนักก่อนจะเห็น value จาก Phase 1 · มักจะ abandon framework ไป
- Course เดิน 1 → 5 ตาม lesson sequence เพราะต้องสอน · ส่วน engagement จริงให้ adopt คนละลำดับครับ
</details>

---

## ✅ Checkpoint (3 นาที)

ตรวจ 5 ข้อใน [`checkpoint.md`](checkpoint.md) ก่อนไป Lesson 1 ครับ

---

## 📍 ก้าวต่อไป · Lesson 1 — Phase 1 Pre-Project & TOR Decoding

```
Start Lesson 1
```

หรือเปิด [`../Lesson-1-Foundations/README.md`](../Lesson-1-Foundations/README.md) ตรงๆ ก็ได้

**ที่จะได้ใน Lesson 1:**

- จะเดิน Phase 1.1 ถึง 1.4 ทีละ sub-task ให้ดูครับ
- ทุก sub-task จะแสดงครบทั้ง Input → Action → Output → Owner → Pass-to → Why-it-matters
- มี 1 sub-task ที่คุณจะลงมือทำเอง คือ 1.1.4 Ambiguity Detection
- ปิดท้ายด้วย F-S20 anti-fab demo ที่จะฝึกตาคุณให้จับตอน AI ตอบผิด

---

## 🆘 ติดตรงไหน?

```
/start-onboarding stuck <สิ่งที่ติด>
```

หรือเปิด [`qa.md`](qa.md) ก่อนก็ได้ครับ
