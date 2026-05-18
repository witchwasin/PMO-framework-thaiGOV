# Lesson 5 · Phase 5 — Closure & Hypercare (ปิด Narrative Arc) 🎬

> **เวลา:** 25 นาที (อ่าน + hands-on + checkpoint)
> **จะได้อะไร:** เดิน Phase 5 ของ SLIS · Hypercare Gap Analysis + Lessons Learned · capture F-/L-/I- จากทั้ง course · ปิด narrative arc ของ engagement
> **ต้องผ่านอะไรมาก่อน:** Lesson 4 (Phase 4) เรียบร้อย · acceptance MOM signed · go-live เสร็จ
> **Hands-on level:** 🔄 บทเรียนแบบ synthesis · มัด SLIS engagement ทั้งหมดเข้าเป็นเรื่องเดียว

---

## 🎬 ตอนนี้เรื่องดำเนินมาถึงไหน · Phase 4 → Phase 5 transition

Phase 4 จบไปแล้ว ตอนนี้ของในมือคุณคือ:

- ✅ Master data migrated · cutover เสร็จ
- ✅ PenTest cert · 3rd-party verified
- ✅ UAT pass · committee acceptance MOM ที่ signed แล้ว (Option B + ข้อสังเกต 5 ข้อ)
- ✅ Go-live · trigger payment milestone แล้ว

**Day 175+ ครับ · Phase 5 เริ่ม** ภารกิจของ phase สุดท้ายนี้คือ — hypercare, lessons, ปิดสัญญา ใช้เวลา 3-6 เดือน จนหมด warranty (SLIS = 12 เดือน · retention release เดือนที่ 30)

Phase 5 คือจังหวะที่ SLIS journey กำลังจบ · เป็นจังหวะที่ framework เรียนรู้จาก engagement นี้ · เพื่อให้ engagement หน้าเริ่มได้เร็วขึ้นกว่าเดิมครับ

---

## 🗺 แผนที่ Phase 5 · 2 Components

```
Phase 5 (Closure & Hypercare · 3-6 months · concurrent with 12mo warranty)
│
├── 5.1 Hypercare Gap Analysis (~3-4 wk + ongoing)
│   └── 5-dim coverage check (duration · SLA · on-site · spare parts · training refresh)
│
└── 5.2 Lessons Learned AI KB (~1 wk + ongoing capture)
    └── F-/L-/I- consolidation · sanitize · ingest to RAG KB · feed next engagement
```

**Deliverable ตอนปิด Phase 5:** Hypercare gap report, SLA monitoring report, lessons learned doc, framework feedback, contract closeout, final payment certification

---

## 📋 5.1 Hypercare Gap Analysis · Day 175-200 (~3-4 สัปดาห์ + ongoing)

<details>
<summary>📌 5.1 Hypercare Gap Analysis (5-dim coverage check)</summary>

| Field | Detail |
|---|---|
| **Action** | Check coverage 5 มิติ — **duration, SLA, on-site presence, spare parts, training refresh** · identify gap แล้ว escalate หรือ remediate |
| **Tool** | **Hypercare Gap Analysis method** (`_methods/Hypercare-Gap-Analysis.md`) |
| **Input** | Contract warranty terms + live system + user feedback + SLA monitoring |
| **Output** | `hypercare-gap-report.md` + remediation plan + escalation log |
| **Owner** | PM + Ops Lead + Tech Lead |
| **Pass to** | Vendor (remediate), Steering (escalate), 5.2 lessons (feed กลับเป็น learnings) |
| **Why** | Hypercare gap คือ silent contract failure · check 5 มิติเพื่อ catch ก่อน warranty หมด |

**5 dimensions:**

1. **Duration** — ระยะ warranty · ตรงกับสัญญาไหม · early warning ก่อน expiry
2. **SLA** — uptime · response time · resolution time · ตาม severity ที่ระบุในสัญญา
3. **On-site presence** — engineer on call ได้ไหม · response time?
4. **Spare parts** — hardware spare พร้อมไหม (ถ้ามี HW)
5. **Training refresh** — train-the-trainer ทำต่อเนื่องไหม · user community ยังตื่นตัวอยู่ไหม
</details>

<details>
<summary>📌 SLA Monitoring · ongoing (รายสัปดาห์/รายเดือน ตามสัญญา)</summary>

| Field | Detail |
|---|---|
| **Action** | Monitor SLA ต่อเนื่อง — publish dashboard, review รายสัปดาห์, แล้ว log incident |
| **Input** | Production telemetry + monitoring stack (จาก ADR-XXXX ของ Phase 2 system-design) |
| **Output** | `sla-monitoring-report.md` รายสัปดาห์ และ `incident-log.xlsx` ต่อเนื่อง |
| **Owner** | Ops Lead + Tech Lead |
| **Pass to** | Steering committee รายเดือน, vendor เพื่อ remediate, และ 5.2 lessons |
| **Why** | Vendor commit ในสัญญาเป็นแบบ "trust but verify" — ต้องมี objective data ไว้เป็น audit-defensible |
</details>

<details>
<summary>📌 Hypercare Closeout · ปลาย warranty</summary>

| Field | Detail |
|---|---|
| **Action** | Final hypercare review — ตัดสิน SLA verdict, approve retention release, แล้วปิดสัญญา |
| **Input** | Data ตลอด hypercare period |
| **Output** | `hypercare-closeout-report.md` + `final-payment-certification.md` (release retention — SLIS retention อยู่ที่ 5%) |
| **Owner** | PM + Customer Authority |
| **Pass to** | Vendor (final payment) และ Archive (audit trail) |
| **Why** | ปิดสัญญาแบบ clean เพื่อกัน liability ค้าง · ต้อง audit-defensible ด้วย |
</details>

---

## 📋 5.2 Lessons Learned AI KB · Day 175-180 (~1 สัปดาห์ + ongoing capture)

<details>
<summary>📌 5.2 Lessons Learned AI Knowledge Base</summary>

| Field | Detail |
|---|---|
| **Action** | Consolidate F-/L-/I- จากทุก phase, sanitize (ตาม HARD RULES § scope-boundary), ingest เข้า KB, แล้ว contribute กลับ framework |
| **Tool** | F-/L-/I- format + sanitize rubric + RAG KB · Phase 5.2 design ตอนนี้ยังเป็น workflow manual · v1.4 roadmap มี plan ว่าจะ automate |
| **Input** | `_findings/` ทั้งหมดจาก Phase 1-5 + per-engagement RAID |
| **Output** | `lessons-learned.md` (รายตัวต่อ engagement) + `framework-feedback.md` (= input ของ adaptation loop ใน WWS v1.5.0+) |
| **Owner** | PM + Tech Lead |
| **Pass to** | Framework owner (witchwasin@gmail.com) + engagement ถัดไป (ผ่าน KB retrieval) |
| **Why** | "Framework's IP moat = adaptation" ครับ ไม่ใช่ template library · KB ทำให้ engagement แต่ละครั้งสอน engagement ถัดไปได้ |
</details>

---

## 🎯 ปิด Narrative Arc · SLIS Journey เสร็จสมบูรณ์

ลองมองย้อนกลับไปทั้ง engagement ของ SLIS ครับ — 18 เดือนที่ผ่านมา:

```
Day 0 (Lesson 0.5)                                          Day 540 (Phase 5 closeout)
     │                                                              │
     ▼                                                              ▼
   TOR landed ──Phase 1 (14d)──Phase 2 (~5wk)──Phase 3 (~11mo)──Phase 4 (~2mo)──Phase 5 (12mo warranty)
     │           Decode +         WBS + FSD +     Build +           UAT +              Hypercare +
     │           Compliance       System Design    Walkthrough      Acceptance         Lessons
     │           Boundary         + ADRs          + Audit          (Committee          KB
     │                                                              De-risking ⭐)
     │
     │← คุณคือ PM · facilitator ของ journey · ไม่ใช่คน build เดี่ยว
     │
     └→ Output ที่จะกลับมา Phase 1 ของ engagement ถัดไป:
        - F-/L-/I- patterns ที่ sanitize แล้ว
        - Method effectiveness data
        - Stakeholder archetype ที่เรียนรู้
        - TOR ambiguity patterns
        - Committee fear profile
```

**Engagement N+1 จะเริ่มได้เร็วขึ้นเพราะ:**

- KB retrieval สำหรับ TOR ambiguity patterns ใน Phase 1.1.4
- Stakeholder archetype มี baseline จาก SLIS-similar engagements
- Method effectiveness scoring (รู้ว่า Stealth Discovery · Committee De-risking work ดีในเคสไหน)
- Framework patches v1.5.0+ จาก I- findings ที่ SLIS contribute มา

---

## 🧠 Continuous Learning Loop · "IP Moat ของ Framework"

```
ENGAGEMENT N             FRAMEWORK             ENGAGEMENT N+1
──────────              ─────────               ──────────────

  Phase 1-5  ──── F-/L-/I- ────►  Patch       Better Phase 1-5
              (during execute)    (between)    (next engagement)

  ▲                                                  │
  └────── KB / lessons ◄─── RAG Knowledge Base ◄──── ┘
                            (Phase 5.2 ingestion)
```

### 3 ประเภทของ Findings · F-/L-/I- (เจาะลึก)

> 🚀 **Accelerated path:** ถ้าคุ้นกับ retro / lessons-learned discipline อยู่แล้ว · skim table แล้วไป Hands-on ACTION 1 (capture 3 findings ของตัวเองจาก course) เลย · จุดสำคัญคือ "เขียนเอง · ห้าม AI ghost-write"

| Tag | ความหมาย | จดเมื่อไหร่ | เอาไปใช้ยังไง | Lifecycle |
|---|---|---|---|---|
| **F-** Friction | สิ่งที่ขัดข้องระหว่าง execute | ต่อเนื่อง · ตอนที่ติด | Surface ให้ PM และ escalate ถ้าใหญ่ | Ephemeral — resolve ภายใน engagement |
| **L-** Learning | สิ่งใหม่ที่ค้นพบ หรือ pattern ที่เกิดซ้ำ | ต่อเนื่อง · หลังเข้าใจแล้ว | เพิ่มใน glossary, ADR, หรือ KB | Permanent — feed RAG KB |
| **I-** Improvement | proposal เพื่อปรับ framework | ต่อเนื่อง · หลังเห็น opportunity | Feed กลับเป็น v1.x.y patch | Cross-engagement — เป็น patch source |

**ความต่างของ F vs L vs I:**

- F = สิ่งที่ **เกิดกับเรา** (passive sufferer)
- L = สิ่งที่ **เราเรียนรู้** (active observer)
- I = สิ่งที่ **เราเสนอ** (proactive contributor)

### Evidence จาก field test · diminishing returns curve

| Field Test | Findings | ต่อ sub-task |
|---|---|---|
| FT#1 OMS (B2B platform) | 68 | 4.7 |
| FT#2 Smart Traffic (Hardware/IoT) | 21 | 1.9 |
| FT#3 Cybersec Licensing (Subscription) | ~12 | 1.5 |

Diminishing returns curve คือ signal ของ framework maturity ครับ ไม่ใช่ว่า test ไม่ดีพอ — เป็น evidence-based

---

## 🏗 Hands-on (12 นาที)

### ACTION 1 · Capture 3 findings จาก course (2 ขั้น · learner-first · crown jewel)

**ACTION 1a · นั่ง reflect คนเดียวก่อน (10 นาที · ห้าม AI เขียนแทน)**

ลองย้อนนึก ~3 ชั่วโมงที่ผ่านมาใน course นี้ แล้วเขียน 3 findings ด้วยตัวเองลง notebook ครับ — จากสิ่งที่ **เกิดกับคุณจริงๆ** ไม่ใช่อะไรที่ generic:

```
F-001 · Friction (เฉพาะที่คุณเจอเอง):
- ติดตรงไหน · Lesson + ACTION เลขเท่าไหร่
- ทำไมติด — vocabulary gap? setup issue? concept ไม่ชัด?
- ใช้เวลากี่นาทีติดก่อน unstuck?

L-001 · Learning (สิ่งใหม่ที่ค้นพบ):
- เพิ่งเข้าใจอะไรที่ก่อน course ไม่เข้าใจ?
- เป็น concept, pattern, หรือ skill?
- จะเอาไปใช้ใน engagement หน้ายังไง · ลองยกตัวอย่าง concrete

I-001 · Improvement (proposal เพื่อปรับ framework):
- ส่วนไหนของ course ที่ design ไม่ถูกที่ในมุมมองคุณ?
- เสนอ patch อะไร · เขียน 1-2 ประโยค
- ผลกระทบที่คาดหวัง: ลด time-to-onboard? · ลด ambiguity? · เพิ่ม transfer learning?
```

> 🚫 **ห้าม:** "AI ช่วยคิดให้หน่อยว่าผมน่าจะติดอะไร" — AI ไม่รู้ว่าคุณติดอะไรจริงครับ จะ fabricate "stuck point" ที่ฟังดูสมเหตุสมผลแต่ไม่ใช่ของคุณ · เป็น anti-pattern ที่ทำลาย feedback loop
> ✅ **ใช่:** เขียนจากความจำจริง · ถ้านึกไม่ออกเลย (course ราบรื่นมาก) เขียนว่า "ไม่มี F · เห็น L: <สิ่งที่ค้นพบ> · I: <ข้อเสนอเล็กๆ>" ดีกว่า fabricate เยอะครับ

**STOP — เขียนเสร็จก่อนไปต่อ** · 3 findings ทุกข้อต้องมา**จากตัวคุณเอง**

---

**ACTION 1b · ให้ AI critique findings**

ใน Claude Code · paste 3 findings ของคุณ + ขอ critique:

```
ผมเพิ่งจบ WWS Onboarding Course (Lessons 0.5 ถึง 4) · ~3 hr
นี่คือ 3 findings ที่ผมเขียนจากประสบการณ์จริง:

F-001: <paste ของตัวเอง>
L-001: <paste ของตัวเอง>
I-001: <paste ของตัวเอง>

ช่วย critique:
1. แต่ละ finding specific พอไหม · debug ได้หรือเปล่า
2. F-001 มี context ครบ (lesson + action) ไหม
3. L-001 actionable in next engagement หรือเป็น generic insight
4. I-001 mergeable (ผม own to draft PR ได้) หรือต้อง elaborate
5. มี dimension ที่ผม miss ไหม · ควรเพิ่ม finding อีกข้อหรือเปล่า
```

**STOP — review AI critique · revise findings** · ตัว final → email witchwasin@gmail.com (real engagement)

### ACTION 2 · Hypercare Gap Analysis · SLIS 5-dim check

ลอง map 5-dim check สำหรับ SLIS ดูครับ · เขียนเองก่อนแล้วค่อยเปิดเฉลย:

```
SLIS post-go-live · 12 mo warranty
1. Duration — warranty 12 mo · พอไหม · มี early warning?
2. SLA — uptime · response · resolution
3. On-site — engineer พร้อมไหม?
4. Spare parts — N/A (software · SLIS)
5. Training refresh — train-the-trainer สำหรับบรรณารักษ์ 220 คน?

Gap ที่น่าจะมี:
```

<details>
<summary>📋 เฉลย</summary>

**Gap ที่น่าจะเจอใน SLIS hypercare:**

1. **Duration:** ✅ 12 เดือนตามมาตรฐาน · plan retention release ที่เดือน 30
2. **SLA:** 🟡 99.5% ตามสัญญา · monitor uptime + p95 response time · report รายสัปดาห์
3. **On-site:** 🟡 220 สาขากระจาย · vendor "remote first" + "on-site within 24 hr critical" · ต้อง verify SLA tier ในแต่ละ region
4. **Spare parts:** N/A (software-only · ข้าม)
5. **Training refresh:** 🔴 **GAP** · บรรณารักษ์ 220 คน + staff turnover · "train-the-trainer" ต่อเนื่องไหม · vendor commit หรือเปล่า · น่าจะเป็น gap

**Action:** Escalate gap "training refresh" ไปที่ Steering · เจรจาขยายขอบเขต vendor หรือวาง internal capability transfer แทน

</details>

### ACTION 3 · ปิด Narrative Arc · Reflect Mode Declaration

ใน Claude Code · พิมพ์:

```
SLIS engagement เริ่มด้วย mode declaration:
- intake_mode: live
- execution_mode: bid
- phase_2_5_strategy: full

หลังเดิน 5 phases · 18 เดือน · acceptance Option B + warranty 12 เดือน
1. Mode declaration ทำให้ flow Phase 2-5 ออกมาเหมือนที่คาด (ตอน Phase 1) ไหม?
2. ถ้าทำใหม่ · จะ adjust mode declaration ส่วนไหน?
3. Lesson สำหรับ engagement ถัดไป — mode declaration ที่ดีหน้าตาเป็นยังไง?
```

→ จุดนี้คือการปิด arc ครับ — กลับมาที่ mode declaration ใน engagement-brief.md แล้วเห็นว่ามันคุม journey ทั้ง 18 เดือนยังไง

---

## ✅ Checkpoint (5 นาที)

ตรวจ 5 ข้อใน [`checkpoint.md`](checkpoint.md) ครับ · บท final แล้ว 🎉

---

## 🎉 Course Complete!

```
🎓
   _____________________________________
  |                                     |
  |   WWS Framework Onboarding Course   |
  |  Course v1.2.1 · WWS v1.4.4+        |
  |                                     |
  |     Course Complete!                |
  |                                     |
  |   ✅ 7 lessons 0 · 0.5 · 1-5        |
  |   ✅ 5 phases walked end-to-end     |
  |   ✅ SLIS journey 18-mo complete    |
  |   ✅ F-/L-/I- 3 findings captured   |
  |                                     |
  |   Next: /wws init (real engagement) |
  |_____________________________________|
```

---

## 📍 ก้าวต่อไป

### 1. เริ่ม real engagement ครั้งแรก

- 🤝 **[`../POST-COURSE-MENTOR-PAIRING.md`](../POST-COURSE-MENTOR-PAIRING.md)** — Week 1-12 pairing checklist กับ Sr PM (recommended สำหรับ engagement แรก · จำเป็นมาก)
- [`../../HOW-TO-CLONE.md`](../../HOW-TO-CLONE.md) — bootstrap engagement repo (SA-aware paths ตั้งแต่ v1.4.1)
- รัน `/wws init` ใน folder ใหม่
- Decode TOR ของจริงผ่าน `/wws tor`

### 2. Reference เจาะลึก (ตอนที่ต้องการ detail)

- [`../../GUIDEBOOK.md`](../../GUIDEBOOK.md) — narrative + executive summary
- [`../../ThaiGov-Sector/IO-REFERENCE.md`](../../ThaiGov-Sector/IO-REFERENCE.md) — Phase IO + Gantt
- [`../../ThaiGov-Sector/_methods/`](../../ThaiGov-Sector/_methods/) — 10 method docs
- [`../../ThaiGov-Sector/Rosetta-Stone.md`](../../ThaiGov-Sector/Rosetta-Stone.md) — PMBOK 7 + PRINCE2 + ISO 21502 crosswalk

### 3. Continuous learning

- ทุก engagement → capture F-/L-/I- ใน `_engagement/_findings/_findings.md`
- Submit `I-` ไปที่ framework owner (witchwasin@gmail.com) → feed v1.x.y patches
- Pair กับ co-PM ไทยช่วง 6 เดือนแรกของ engagement แรก (cultural learning curve)

### 4. Course feedback (สำคัญมากครับ)

- Email: witchwasin@gmail.com (subject: "WWS Onboarding Course v1.2.1 Feedback")
- ส่ง F-/L-/I- 3 ข้อจากตัวคุณ (ACTION 1) มาให้ — เป็นข้อมูลที่ valuable มาก
- Course v1.3.0 จะปรับ based on feedback ของคุณ

---

## 🆘 ติดตรงไหน?

```
/start-onboarding stuck <ปัญหา>
```

หรือ email feedback ตรงมาที่: `witchwasin@gmail.com`

---

## 🎓 ขอแสดงความยินดีครับ!

หลังจบ course นี้ คุณรู้พอที่จะ:

- ✅ Decode Thai gov TOR ด้วย `/wws tor` 9 sub-tasks
- ✅ Scan keyword traps ด้วย AI prompt `05-ambiguity-detection`
- ✅ Match scenario → method (จาก 10 methods)
- ✅ แตก WBS + design System + ADRs (SA Track sub-tasks v1.4.0)
- ✅ Build Evidence Pack 8 docs + ใช้ 3-Option Frame · Committee De-risking ⭐
- ✅ Capture F-/L-/I- และ feed เข้า continuous learning loop
- ✅ Spot wrong AI output (F-S20 anti-fab discipline)

→ **เริ่ม real engagement ได้แล้วครับ 🚀**

SLIS journey จบลงตรงนี้ · แต่ journey ถัดไปจะดีขึ้นเพราะ framework เรียนรู้จากคุณไปแล้ว
