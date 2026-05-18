---
name: wws-stakeholder-discovery
description: Pre-TOR Socratic interview — Question discipline + ambiguity gating ก่อน wws-tor-decode. ใช้เมื่อยังไม่มี TOR ชัดเจน หรือ stakeholder ความต้องการ vague. ดึง requirement จาก stakeholder ทีละข้อ + score ambiguity จนพร้อม decode. แก้ TOR ไทยที่มัก vague + ลด re-work ใน Phase 1. Trigger keywords - "ก่อน TOR", "เริ่ม engagement", "stakeholder ยังไม่ชัด", "Socratic interview", "discovery interview", "requirement vague", "ดึง requirement", "Pre-TOR", "ลูกค้ายังไม่มี TOR"
origin: WWS Framework (inspired by oh-my-claudecode `deep-interview` — Ouroboros Socratic + ambiguity scoring · adapted for Thai PMO stakeholder elicitation)
version: 0.1.0
triggers:
  - "ก่อน TOR"
  - "เริ่ม engagement"
  - "stakeholder ยังไม่ชัด"
  - "Socratic interview"
  - "discovery interview"
  - "requirement vague"
  - "ดึง requirement"
  - "Pre-TOR"
  - "ลูกค้ายังไม่มี TOR"
  - "ความต้องการยังไม่ชัด"
related_skills:
  - wws-tor-decode
  - wws-findings
  - wws-decision-log
  - wws-method-pick
---

# WWS Stakeholder Discovery Skill (Pre-TOR Socratic)

> **Domain:** Pre-TOR stakeholder elicitation · Socratic question discipline · ambiguity gating
> **Position:** Comes BEFORE `wws-tor-decode` — เมื่อ TOR ยังไม่ exist หรือ vague เกินกว่าจะ decode
> **Inspired by:** OMC `deep-interview` (Ouroboros Socratic + mathematical ambiguity scoring) · adapted for Thai PMO pre-engagement
> **Source of Truth:** `<engagement>/_discovery/YYYY-MM-DD_session-NN.md` + `_discovery/synthesis.md`

---

## 🎯 When to use

- Stakeholder บอก "อยากได้ระบบ X" แต่ยังไม่มี TOR / spec
- TOR draft มาแต่ section หลายตัวว่า "ตามที่ตกลง" (vague)
- ก่อนรับงาน — ต้อง elicit scope/budget/timeline expectation
- Pre-bid stage — กำหนดว่าจะ bid / decline / negotiate scope
- ก่อนเขียน proposal — ต้องเข้าใจ outcome ที่ stakeholder ต้องการจริง (ไม่ใช่แค่ output)
- หลัง first MOM ที่ยังเหลือ ambiguity เยอะ

## 🚫 Do NOT use for

- TOR exist แล้ว + ครบถ้วน → ใช้ `wws-tor-decode` แทน
- Routine clarification ระหว่าง execution → ใช้ `clarification-queue.md.tmpl`
- Stakeholder อยากแค่ brainstorm (ไม่ใช่ commitment yet) → ใช้ learn / brainstorm session
- Internal team alignment (ไม่ใช่ stakeholder) → ใช้ daily-standup / weekly-retro

---

## 📐 6 Clarity Dimensions (score 0-10 ต่อรอบ)

ทุก discovery session score 6 มิติ · target ≥ 8/10 ทุกตัว ก่อน promote ไป TOR

| Dim | ชื่อ | Question แกน |
|---|---|---|
| **D1** | **Outcome** | ผู้ใช้/องค์กรจะดีขึ้นยังไง? (ไม่ใช่ feature) |
| **D2** | **Scope** | อะไรอยู่ใน · อะไรอยู่นอก (in/out lists) |
| **D3** | **Constraint** | Budget · Timeline · Tech · ระเบียบ · Compliance |
| **D4** | **Stakeholder** | ใครตัดสินใจ · ใครได้รับผลกระทบ · ใครเซ็น |
| **D5** | **Acceptance** | อะไรคือ "เสร็จ" — measurable หรือ subjective |
| **D6** | **Risk** | Worst case ที่ stakeholder กลัวมากที่สุด |

**Weighted scoring (default):**
- Outcome 25% · Scope 20% · Acceptance 20% · Constraint 15% · Stakeholder 10% · Risk 10%
- Composite ≥ 80/100 = ready for TOR decode

---

## 🔄 Workflow

### Step 0 — Initialize discovery folder
```
ถ้า <engagement>/_discovery/ ไม่มี → ขอ confirm ก่อน create:
  - session log: YYYY-MM-DD_session-NN.md
  - synthesis: _discovery/synthesis.md
```

### Step 1 — Brownfield/Greenfield detection
```
Brownfield = มี existing system / past project / legacy ที่อ้างอิง
Greenfield = ของใหม่ทั้งหมด

→ ถ้า brownfield: ขอ archive bundle / legacy doc ก่อน เริ่มถาม
→ ถ้า greenfield: ดู R03 Thai-Gov-IT-Project-Lifecycle เป็น guide
```

### Step 2 — Round 0: Topology enumeration (one-time gate)
```
ถาม 1 คำถามใหญ่: "Engagement นี้มี component หลักๆ อะไรบ้าง?"
→ ใช้ stakeholder คำตอบ lock เป็น "top-level component list"
→ ห้ามแก้ scope topology ในระหว่าง interview (ทำใน supersede session ถ้าจำเป็น)
```

### Step 3 — Question Loop (Socratic discipline)

**กฎเข้ม:**
- ✋ ถาม **ทีละข้อ** — ห้าม batch (เหมือน OMC deep-interview)
- 🎯 ยิงไปที่ **weakest dimension** เสมอ — pre-state ก่อนถาม ("ตอนนี้ Acceptance score 4/10 — weakest · ผมจะถามเรื่อง acceptance criteria")
- 🔬 หลีกเลี่ยง "What do you want?" → ใช้ "What are you assuming?" / "If X breaks, what would prove it?"
- 📊 หลังทุก answer → re-score 6 dimensions + show transparently
- 🛑 Early exit allowed (user "พอแล้ว") + clear warning ถ้า score ยังต่ำ

**Question bank ตัวอย่าง (per dimension):**

**D1 Outcome:**
- "ถ้า project นี้สำเร็จ 100% — เปลี่ยน metric ตัวไหนของหน่วยงาน? เปลี่ยนเท่าไหร่?"
- "ถ้าไม่ทำ project นี้ — อะไรจะแย่ลง? Quantify ได้ไหม?"

**D2 Scope:**
- "Feature X1, X2, X3 — แต่ละตัวอยู่ใน scope ไหม? ถ้าไม่ — phase ไหน?"
- "User segment ไหนใช้บ้าง — ครอบคลุมหรือ subset?"

**D3 Constraint:**
- "Budget ceiling เท่าไหร่ · ห้ามเกินกี่ %?"
- "Timeline hard deadline หรือ flexible? เกี่ยวข้องกับ event อะไร (งบประมาณรอบ / ฤดูกาล)?"
- "ระเบียบ / กฎหมาย ที่ผูก: พรบ.จัดซื้อ / PDPA / ITA / industry-specific?"

**D4 Stakeholder:**
- "ใครเซ็น go-live? ใครเซ็นรับงาน?"
- "Steering committee structure — ทีมไหน rep, decision authority?"
- "Internal champion ที่ผลักดัน — sponsor ของจริงหรือ proxy?"

**D5 Acceptance:**
- "อะไรคือ 'เสร็จและรับมอบงาน' — เกณฑ์ที่ตรวจสอบได้?"
- "ถ้า output ทำงานแต่ผู้ใช้ไม่ใช้ — รับมอบไหม?"

**D6 Risk:**
- "ถ้า project ล้ม — worst case คืออะไร? อะไรกระทบ?"
- "Past project ที่คล้ายกัน — เคยมีปัญหาอะไร?"

### Step 4 — Ambiguity gate check (every round)

```
After each answer:
  re-score 6 dims
  composite = Σ (score × weight) × 10
  
  if composite >= 80:
    propose "ready for TOR decode" (await user approval)
  elif composite < 50:
    flag "high ambiguity — need 3-5 more questions"
  else:
    continue, target weakest dim
```

### Step 5 — Synthesis + handoff

เมื่อ gate pass:
1. **Write synthesis** ใน `_discovery/synthesis.md`:
   - 6-dimension snapshot (final scores)
   - Outcome statement (1 line)
   - Scope in/out lists
   - Constraints (budget · timeline · regulatory)
   - Stakeholder map (2-tier: funding · operational)
   - Acceptance criteria (≥ 3 measurable)
   - Top 3 risks + mitigation candidates
2. **Capture findings** — F-/L-/I- ระหว่าง interview → `_findings.md`
3. **Capture decisions** — ทุก scope cut / methodology choice → ADR
4. **Handoff to `wws-tor-decode`** — synthesis เป็น input · skip 1.1.1 RAW Intake ถ้า greenfield

### Step 6 — Early exit (user override)

ถ้า user "พอแล้ว" / "ไม่ต้องถามเยอะ":
- Save current state + score
- Write "pending approval" spec (composite < 80)
- Warn user explicitly: "ambiguity ยังสูง — มี risk Y, Z · proceed ที่ความเสี่ยงนี้?"
- **ห้าม** auto-proceed to TOR decode ถ้า user ไม่ approve

---

## 🤖 AI Augmentation

- **Targeted questioning** — Claude pick question จาก bank ตาม weakest dim
- **Anti-assumption detection** — flag stakeholder answer ที่ vague ("เหมือนๆ กัน", "ตามปกติ") → re-ask
- **Brownfield context** — Claude อ่าน archive bundle ก่อน + ใช้เป็น grounding (ไม่ re-ask facts จากเอกสาร)
- **Score transparency** — แสดงตาราง 6-dim ทุกรอบ · ห้ามซ่อน
- **Synthesis drafting** — เมื่อ gate pass → draft synthesis · user verify ทุกข้อ

---

## ⚠️ Anti-patterns

- ❌ Batch questions ใน prompt เดียว → answer ผิวเผิน · interview กระจาย
- ❌ Ask "What do you want?" → vague answer · ใช้ "What would prove X is broken?" แทน
- ❌ Skip Round 0 topology gate → discover scope creep ใน Round 5 (เสียเวลา)
- ❌ Score ambiguity แต่ไม่แสดง user → ไม่ transparent
- ❌ Force gate pass → stakeholder ไม่พร้อม + TOR decode ลำบาก
- ❌ Capture PII ของ stakeholder ใน session log → CB-16 violation (role only)
- ❌ Mix discovery กับ proposal-pitching → bias ทางคำตอบ · แยก 2 session
- ❌ Skip synthesis → discovery effort หาย, downstream phase ไม่ได้ใช้

---

## ✅ Quality Gate

ก่อน close discovery + handoff to TOR decode:
- [ ] Round 0 topology locked + agreed
- [ ] 6 dimensions scored + composite ≥ 80/100
- [ ] Synthesis written + user verified
- [ ] Findings F-/L-/I- captured
- [ ] Major scope/methodology decisions → ADR
- [ ] No customer PII in session log (CB-16)
- [ ] Handoff explicit: "ready for `wws-tor-decode`" หรือ "pending approval"

---

## 🇹🇭 Thai-Sector Adaptations

### ThaiGov (pre-bid / pre-TOR)
- เพิ่ม dimension implicit: **D7 Politics** — internal alignment ระหว่าง bureaus / ministries (ถามได้แต่ระวัง PII)
- ระเบียบจัดซื้อ 2560 ต้องชัดก่อน: "งานนี้ method ไหน — e-bidding / สอบราคา / specific method?"
- Compliance pre-check: ITA · PDPA · DGA standards ตอน scope discovery (ไม่ใช่หลัง bid)

### ThaiGeneral
- Sprint zero compatibility — ถ้า stakeholder ตอบ "เริ่มเลย" → ใช้ MVP scoping approach (ดู ThaiGeneral Phase 1.3)
- Outcome metric weighted สูงสุด (commercial = outcome-first)
- Discovery sprint method (Jake Knapp) compatible — ดู `_methods/Discovery-Sprint.md`

---

## 🔗 Cross-References

- Source: `<engagement>/_discovery/`
- Related skills:
  - [`wws-tor-decode`](../wws-tor-decode/SKILL.md) — downstream (after gate pass)
  - [`wws-findings`](../wws-findings/SKILL.md) — capture F-/L-/I- during discovery
  - [`wws-decision-log`](../wws-decision-log/SKILL.md) — scope/methodology decisions → ADR
  - [`wws-method-pick`](../wws-method-pick/SKILL.md) — Stealth Discovery method (Phase 1) compatible
- Templates: `_shared/templates/inventory.yaml.tmpl` (synthesis can pre-populate inventory)
- Inspiration: OMC `deep-interview` SKILL · Ouroboros project · "Mom Test" by Rob Fitzpatrick
