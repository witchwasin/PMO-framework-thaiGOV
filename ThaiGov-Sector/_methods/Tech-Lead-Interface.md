# Method: Tech Lead Interface

> **Tagline:** "Make PM↔SA/Tech Lead handoff explicit — structured questions at every phase boundary, signed off in writing"
> **Status:** v1.0.0 (2026-05-18) · **10th Signature Method** · ships with WWS v1.3.2 · pairs with v1.4.0 SA sub-tasks
> **Context:** Generic methodology — Thai gov + private sector applicable · advisor-suggested at v1.3.0 design session · ships per D-PCC08

---

## 🎯 เมื่อไหร่ใช้

**Primary use cases:**
- PM ไม่ใช่สาย tech · ต้องทำ phase-boundary decision (WBS sign-off · FSD baseline · acceptance) · ต้องอาศัย SA/Tech Lead แต่ไม่รู้จะถามอะไร
- Vendor proposal มี SA/Tech Lead แต่ customer-side PM ไม่มี → handoff gap
- Knowledge transfer ระหว่าง phase ขาด · PM งงว่า vendor commit อะไรไปแล้ว
- SA/Tech Lead พูดเป็น technical jargon · PM ไม่กล้าถาม "หมายความว่ายังไง" → assumption drift
- Project ที่มี multiple tech roles (BA · SA · Sol Arch · TL) · PM ไม่รู้ใครรับผิดชอบอะไร
- หลัง phase exit เจอ "surprise tech blocker" บ่อย (= handoff failure indicator)

**ไม่เหมาะ:**
- Engagement เล็ก · single PM doubling as TL = ไม่มี handoff to formalize
- Internal team ที่ทำงานด้วยกันยาว · informal handoff stable แล้ว
- งาน research/exploration ที่ scope ลื่นไหล (structured Q เร็วเกินไป)
- PM ฝั่ง vendor ที่ commit ลูกค้าโดยตรง (ใช้ `Walkthrough-Approval.md` แทน)

---

## 💡 Why it works

### Root cause analysis · PM↔Tech handoff fail ตรงไหน?

ทุก project ที่ PM ไม่ใช่ tech persona + ทำงานกับ SA/TL จะมี **4 phase boundaries** ที่ handoff สำคัญ:

| Boundary | What is being handed over | Without method = fail pattern |
|---|---|---|
| **End of Phase 1.1 (TOR Decode)** | "Tech assumptions extracted from TOR" → SA owns | PM แตก WBS โดยไม่รู้ TOR mandate tech อะไร |
| **End of Phase 2.1 (WBS baseline)** | "WBS includes all tech work packages" → SA approves | WBS ขาด CI/CD · observability · DR · integration test |
| **End of Phase 2.2 (FSD baseline)** | "FSD ready for build · ADR documented" → SA owns | Dev เริ่มสร้าง → กลับมาแก้ design = re-work |
| **End of Phase 3.1 (Sprint 0)** | "Dev team + infrastructure ready for sprint 1" → TL owns | Sprint 1 stall เพราะ env/cred/access ไม่พร้อม |

**Common failure mode:**
- PM ไม่ถามเพราะกลัวดูไม่รู้
- SA/TL ลืม mention เพราะ "PM น่าจะรู้แล้ว"
- ตกลงปากเปล่า — ตอน gap เกิด · ไม่มีหลักฐาน "ใคร commit อะไร · เมื่อไหร่"

### Mechanism · structured handoff ทำงานยังไง

```
Without method                          With Tech Lead Interface
─────────────                          ────────────────────────
PM "ผมก็คิดว่า cache อยู่ใน WBS"      PM: "Boundary #2 · Q: 'WBS รวม
SA "ผมไม่เห็นว่าใส่นะ"                cache + queue + observability
[หลัง sprint 3 เพิ่งเจอ gap]           ครบไหม?'"
                                       SA: "ยังไม่ครบ · ต้องเพิ่ม X Y Z"
                                       [Update WBS · sign-off · ไม่มี
                                        surprise sprint 3]

PM "Vendor commit อะไรนะ?"            PM: "Boundary #3 sign-off form
SA "อันที่คุยใน meeting วันก่อน"       มี: vendor commit '99.9% SLA
                                        measured at API gateway · with
[หลัง audit ขอ evidence]               5-min granularity · vendor signed'"
[ทุกคนหา meeting ที่ไหน?]
```

**Method ไม่ใช่ "ทำให้ PM กลายเป็น tech"** — มันคือ **"ทำให้ handoff explicit ในรูปแบบที่ทุก persona รู้ว่าใคร commit อะไร · เมื่อไหร่ · เป็น writing"**

---

## 🔧 How to execute

### Setup · Define 4 boundary interfaces

แต่ละ engagement กำหนด 4 interface meetings ใน schedule ตั้งแต่ Phase 1:

| Boundary | Cadence | Participants | Duration |
|---|---|---|---|
| **#1 — End of Phase 1.1** | 1 ครั้ง · หลัง 1.1.7 Clarification answer มาจาก TOR owner | PM + SA + (Tech Lead consult) | 60 min |
| **#2 — End of Phase 2.1** | 1 ครั้ง · ก่อน WBS sign-off | PM + SA + Tech Lead | 90 min |
| **#3 — End of Phase 2.2** | 1 ครั้ง · ก่อน FSD baseline → dev start | PM + SA + Tech Lead + (Vendor lead) | 60-90 min |
| **#4 — End of Phase 3.1** | 1 ครั้ง · หลัง Sprint 0 setup · ก่อน Sprint 1 | PM + Tech Lead + (Sprint master) | 45 min |

### Step 1 · Send standard question list (1 day before)

PM ส่ง standard question list ก่อน meeting 1 วัน — SA/TL **ห้ามตอบ async** · มาตอบในห้อง

**Boundary #1 — Tech Assumption Handoff (5 questions)**

1. TOR ระบุ tech constraint อะไรที่ vendor ต้องปฏิบัติตาม? (on-prem · DB lock-in · gov-mandated stack · ฯลฯ)
2. TOR signal scale ใหญ่ไหม? (user volume · integration count · public-facing) — output ของ 1.1.9 Tech Scale Scan
3. มี integration mandate กี่ระบบ? (ThaID · e-GP · DGA Connect · ฯลฯ) · ระบบไหน sandbox available?
4. Tech assumption ที่ "TOR ไม่ระบุ but vendor proposal สมมุติ" คืออะไรบ้าง?
5. Risk ที่ใหญ่ที่สุดถ้า assumption ผิด · คืออะไร · mitigation อะไร?

**Boundary #2 — WBS Tech Review (5 questions)**

1. WBS ครอบ 8 infrastructure categories (per `wbs-infrastructure-checklist.md`) ไหม? · category ไหน gap?
2. CI/CD · observability · backup · DR · มี task ใน WBS · มี owner ไหม?
3. Integration tasks แตกต่อ partner system หรือลumped? (lumped = under-estimate)
4. Tech debt / migration tooling task · มีอยู่ใน WBS หรือเปล่า?
5. SA approve WBS baseline หรือไม่? · ถ้าไม่ · what's needed before approve?

**Boundary #3 — FSD + ADR Handoff (4 questions)**

1. FSD section ครอบครบทุก REQ ใน RTM ไหม? · REQ ไหนยังไม่ design?
2. ADR (Architecture Decision Record) มีกี่ records · ระบุ "เลือก X เพราะ Y · ปฏิเสธ Z"?
3. System Design diagrams (component · sequence · deployment) มีครบไหม?
4. Dev team สามารถเริ่มสร้างจาก FSD โดยไม่ต้องถาม SA เพิ่ม กี่ %? (target ≥ 80%)

**Boundary #4 — Dev Readiness Handoff (5 questions)**

1. Dev env · staging env · access · credentials · เซ็ตเสร็จแล้วยัง?
2. CI/CD pipeline ขั้น minimum (commit → test → deploy to dev) เดินได้แล้วหรือยัง?
3. Sprint 1 backlog refined · estimated · committed ใครเป็น owner?
4. Definition of Done สำหรับ stories · ทีม align หรือเปล่า?
5. Sprint cadence + ceremony schedule · lock ไหม?

### Step 2 · Meeting structure (constant per boundary)

```
Tech Lead Interface Boundary Meeting Agenda
──────────────────────────────────────────────
0. Pre-meeting (5 min before)
   - PM check: question list ส่งครบ · participants ครบ · room/Zoom ready
   - SA/TL: bring concrete artifacts ตามคำถาม (ห้ามตอบจากความจำ)

1. Open (5 min)
   - PM: "วันนี้ Boundary #X · sign-off ผ่านแล้วเข้า Phase Y · agenda มี Q 1-5"
   - All confirm: "ทุกคนเข้าใจ purpose meeting"

2. Walk questions (45-70 min · depend on boundary)
   - PM อ่าน Q1 · SA/TL ตอบ · show artifact
   - PM probe: "ขอ paraphrase: คุณกำลังบอกว่า X ใช่ไหม?"
   - Capture answer ใน structured form (template ด้านล่าง)
   - ถ้าตอบไม่ได้ · ระบุเป็น OPEN ITEM · assign owner + due

3. Surface open items (10 min)
   - Review OPEN ITEMS list · ทุก item ต้องมี owner + due
   - ระบุ "boundary นี้ผ่าน with conditions" · หรือ "ปิดไม่ได้ · re-schedule"

4. Sign-off (5 min)
   - PM + SA (+ TL ที่ relevant) เซ็น sign-off form
   - Form ระบุ: boundary # · date · decisions captured · open items list
   - Form save ใน `_engagement/handoffs/boundary-N-YYYY-MM-DD.md`
```

### Step 3 · Sign-off form template

```markdown
# Tech Lead Interface — Boundary #N Sign-off

**Engagement:** <name>
**Date:** YYYY-MM-DD
**Phase boundary:** End of Phase X.Y → Phase X.Z

**Participants (signed):**
- PM: <name>
- SA: <name>
- Tech Lead: <name> (if applicable)
- Vendor lead: <name> (if applicable)

## Questions & Answers

### Q1: <question text>
**Answer:** <SA/TL structured answer>
**Evidence/artifact:** <link>
**Open item:** None / <description · owner · due>

### Q2: ...

(repeat for all questions)

## Open items
| # | Description | Owner | Due | Status |
|---|---|---|---|---|

## Decisions captured
- D1: <decision · rationale>

## Boundary verdict
- [ ] ✅ PASS — proceed to next phase
- [ ] ⚠️ PASS WITH CONDITIONS — proceed but track open items
- [ ] ❌ FAIL — re-schedule when open items resolved

## Signatures
PM: ____________________  Date: ____
SA: ____________________  Date: ____
TL: ____________________  Date: ____
```

### Step 4 · After meeting · Lock the handoff

- **Within 24 hr:** Distribute signed form ให้ทุก participant · post ใน engagement repo
- **Within 1 week:** Open items → RAID register · owner + due tracked
- **Next phase start:** Reference handoff form ใน phase kickoff · "ตามที่เรา signed off ใน boundary #N"
- **Audit defense:** ถ้า later ถูก audit "ใครตัดสินใจ X" · handoff forms = evidence trail

---

## ❌ Anti-patterns

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| "ทำงานด้วยกันยาวแล้ว · skip handoff" | Assumption drift accumulate · ตอน change บุคคล = total loss | Run method ทุกครั้งแม้รู้จักกัน · 30 min ดีกว่า re-work 3 sprint |
| SA/TL ตอบ async ก่อน meeting | ไม่มี dialogue · PM ไม่ probe → ambiguity stay | Question list ส่ง preview · ตอบในห้องเท่านั้น |
| PM ไม่ถาม Q ที่ตัวเองไม่เข้าใจ | กลัวดูไม่รู้ · assumption stay hidden | Standard Q list = PM ไม่ต้อง improvise · ถาม per script |
| Skip sign-off form | "ตกลงปากเปล่าก็พอ" → ตอน gap = he-said-she-said | Form mandatory · 1 sheet · 5 min ทำ |
| Run method ไม่ตามลำดับ | Boundary #3 ก่อน #2 = dependency break | Boundary 1→2→3→4 strict order |
| Use สำหรับ "informal sync" | Method = formal handoff · ถ้าใช้ informal = ceremony bloat | Informal sync ทำได้ · แต่ Boundary meeting = scheduled formal |
| Vendor PM อยู่คนเดียวฝั่ง tech | Customer-side PM + SA missing → vendor commit one-sided | Customer-side SA required · ถ้าไม่มี · บอก vendor commit จะ light |
| Boundary #4 ทำตอน Sprint 1 เริ่มแล้ว | Late · sprint 1 stall · team idle | Boundary #4 = before sprint 1 · ไม่ใช่ during |

---

## 🎯 Outcome Signal

**Working:**
- ✅ 4 boundary forms signed before each phase exit (100% completion rate)
- ✅ ทุก phase exit MOM อ้าง boundary handoff form
- ✅ RAID ไม่มี "surprise tech blocker" หลัง phase exit (= assumption captured ทันเวลา)
- ✅ Open items ถูก closed ตาม due date · ไม่ค้าง > 2 sprint
- ✅ Audit defense: "decision X เกิดที่ boundary #2 · ดู form 2026-MM-DD" — answerable in 5 sec
- ✅ Sprint 1 เริ่มได้ on time · ไม่ stall

**Failing:**
- ❌ Boundary form ค้าง 1+ สัปดาห์ หลัง meeting · = participants ไม่ commit
- ❌ Boundary verdict = "PASS WITH CONDITIONS" + open items ค้าง 3+ sprint = method becomes facade
- ❌ Phase exit เจอ tech gap ที่ Q list ถามแล้ว = boundary meeting ไม่ probe deep พอ
- ❌ Vendor commit ใน boundary form ทีหลังถูกเปลี่ยน = sign-off ไม่ binding · process broken
- ❌ Same PM ตอบ "ผมไม่รู้" บ่อย — ทีม structure อาจ wrong (PM ใช่ persona ไหม?)

---

## 🔗 Cross-Refs

### Pairs with sub-tasks
- `Phase-1-Pre-Project-TOR-Decoding/1.1-TOR-Ingestion/1.1.9` — Tech Scale Scan feeds Boundary #1
- `_shared/prompts/10-tech-scale-scan.md` — v1.3.1 prompt for 1.1.9
- **v1.4.0 sub-tasks** (per D-PCC08):
  - 1.1.5.5 Tech Assumption Extraction → Boundary #1 (SA-owned full version)
  - 2.1.4 WBS Tech Review → Boundary #2 (SA formal approve)
  - 2.2.6 System Design + ADR → Boundary #3 (SA owns)
  - 3.1.2 Detailed Design Review → Boundary #4 (SA + TL)

### Pairs with other methods
- `Walkthrough-Approval.md` — same time-boxed approval pattern · but for vendor not internal handoff
- `Committee-De-risking.md` — Boundary #3+#4 evidence pack supports committee meetings later
- `Visitor-Pattern.md` — PM ใช้ Co-Designer persona ใน Boundary meetings · ไม่ใช่ Curious Learner
- `Black-Box-Initiative.md` — ถ้า SA/TL "answer too vague" repeatedly → escalate via this method

### Pairs with templates
- `_shared/templates/RAID-log.md` — open items go here
- `_shared/templates/MOM.md` — boundary form references in MOM

### Pairs with checklists
- `_shared/checklists/wbs-infrastructure-checklist.md` — used during Boundary #2 walk-through
- `_shared/checklists/phase-1-exit.md` · `phase-2-exit.md` · `phase-3-exit.md` — boundary form is exit criterion

---

## 📈 Evidence base

- **Advisor critique** (2026-05-18 v1.3.0 design session) — flagged "wrong-cure framing" risk · suggested this method as alternative to glossary-first
- **Author audit** (2026-05-18 post-v1.3.0 ship) — identified PM↔Tech handoff as structural gap that content layer doesn't fix
- **Pattern observation:** Across non-tech PM engagements · phase exit gaps trace back to handoff missing · not domain knowledge missing
- **Comparable patterns:**
  - SAFe `PI Planning` formal sync (private sector parallel)
  - PRINCE2 `Managing Stage Boundaries` process (formal handoff theme)
  - GDS Service Manual `Service Assessments` (UK gov gate review parallel)

> WWS adapts: doesn't require certification · doesn't need full process maturity · just 4 structured 1-hr meetings + sign-off form

---

## 📜 Version

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-18 | Initial · 10th Signature Method · ships with WWS v1.3.2 · advisor-suggested alternative at v1.3.0 design · ships per D-PCC08 staged plan |
