# Method: Black Box Initiative

> **Tagline:** "Bottleneck คือการรอคน ไม่ใช่งาน — ลบ single-owner · sync only · time-boxed"
> **Status:** v0.3.4 (2026-05-16) — generic methodology · scope-boundary compliant

---

## 🎯 เมื่อไหร่ใช้

- ทีมติด "data 100% culture" — ทุกอย่างต้องครบ 100% ก่อนเริ่ม → ระบบหยุดชะงัก
- มี **single owner** ของ ambiguous task → คนนั้นกลายเป็น bottleneck
- Review cycle ดึงนานเพราะรอ async feedback (email · doc comment · message)
- Workshop / decision session ที่จบไม่ได้เพราะข้อมูลขาด
- โครงการ rescue / takeover ที่ momentum ตกแล้ว ต้อง force restart

## 💡 Why it works

- **"Bottleneck ของงาน complex ไม่ใช่ effort — แต่เป็นการรอข้อมูลจากคนคนเดียว"**
- Async review loop (email + 2-week wait + 3 rounds) = velocity killer · เพราะ "ไม่มีใครเริ่ม · ไม่มี deadline · ไม่มี decision"
- Sync-only session + time box + everyone-in-room = decision happens **ที่ session นั้น** · ไม่กลับเป็น loop
- PO/PM **เข้าไปรับ task ที่คลุมเครือสุด** → pilot-clear the path · ทีมเห็น example · จะ unblock เอง
- "Black Box" framing = ปล่อยให้ feedback raw (ไม่ defend ระหว่าง walk) → stakeholder feel heard · ไม่กลับมา argue async

## 🔧 How to execute

### Step 1 — Diagnose: ที่ stuck เพราะอะไร

ก่อน apply Black Box → ระบุ root cause:

| Symptom | Root cause | Black Box ใช้ได้? |
|---|---|---|
| Review email ไม่ตอบ | Async + single owner | ✅ Yes |
| "ขอข้อมูลเพิ่มก่อน" loop | Data 100% culture | ✅ Yes |
| Task คลุมเครือ ไม่มีใครหยิบ | No PO ownership | ✅ Yes (PO เข้าไปหยิบเอง) |
| Stakeholder ลังเลตัดสินใจ | No authority in room | ❌ Need different fix (escalate) |
| Technical blocker จริง | Missing skill/access | ❌ Need different fix (resource) |

### Step 2 — Three cadence rules (apply พร้อมกัน)

**Rule 1 — Time box review · ที่เหลือเข้า backlog**

- ทุก session มี **fixed duration** (ใช้ `Time-Box-Method.md` enforcement)
- ที่ไม่จบใน box → enter backlog · ไม่ extend session
- ห้ามขยายเวลา · ไม่ว่ามีคนยังอยากพูด

**Rule 2 — PO/PM เข้าไปรับ task คลุมเครือสุดเอง**

- หา task ที่ "ไม่มีใครอยากหยิบ" / "ข้อมูลไม่ครบ" / "scope ไม่ชัด"
- PO/PM **หยิบเอง · ทำเป็น example** (ทำ 80%, ที่เหลือ team หยิบต่อ)
- Modeling: "ผมรับเอง, ที่เหลือต่อยอด" → ทีมเลียนแบบ
- ห้าม "ส่งกลับเป็น ขอข้อมูลเพิ่ม" → จะกลายเป็น async loop อีกรอบ

**Rule 3 — ลบ "Owner คนเดียว" · ทุกคนเข้า sync session พร้อมกัน**

- ห้ามมี "task owner" ที่คน async waiting
- ทุก ambiguous decision = **schedule sync session ทันที** (ใน 24-48 hr)
- ทุก stakeholder อยู่ในห้องพร้อมกัน · ตัดสินใจในห้อง · no homework
- หลัง session → action item มี multiple owners (cross-functional) · ไม่ใช่ "PM owner everything"

### Step 3 — Run sync session under Walkthrough cadence

(ดู `Walkthrough-Approval.md` สำหรับ 90-min template)

Black Box ใน session:
- 10 min — context recap (จุดที่ stuck)
- 45 min — walk artifact · ห้าม defend
- 20 min — feedback collection (sticky/form) · ไม่พูดแทรก
- 15 min — categorize + decide (must-fix / nice-to-have / out-of-scope)
- **Decision on the spot · sign-off ก่อนออกจากห้อง**

### Step 4 — Post-session: action ที่ multi-owner

- Action item ใน Jira/Trello ทันที (ก่อน stakeholder ออกจากห้อง)
- Owner = role, ไม่ใช่ "PM only"
- Due date ใน 1 sprint cycle หรือสั้นกว่า
- No "ขอข้อมูลเพิ่ม" → ถ้าเจอ ambiguity ใหม่ → PO/PM หยิบเอง (Rule 2)

### Step 5 — Maintain cadence (ไม่ใช่ one-time event)

- Black Box ไม่ใช่ rescue session ครั้งเดียว — เป็น **operating culture**
- ทุก milestone → Black Box session
- ทุก review → time-boxed + sync-only
- ทุก ambiguous task → PO/PM หยิบเอง (modeling)
- ค่อย ๆ shift team culture จาก async → sync · จาก single-owner → shared-ownership

## ⚠️ Anti-patterns

- ❌ **PO/PM ไม่กล้าหยิบ ambiguous task** — ทีมจะไม่เลียนแบบ · Black Box fail
- ❌ **Sync session ที่ stakeholder คนสำคัญไม่มา** — ตัดสินใจไม่ได้ · reschedule
- ❌ Allow **async feedback หลัง session** — กลับสู่ infinite loop
- ❌ **"Owner คนเดียว"** กลับเข้ามาเงียบ ๆ หลัง 2-3 session — culture revert
- ❌ Black Box framing เป็น "judgement session" — stakeholder defensive · raw feedback หาย
- ❌ Apply Black Box กับ **technical blocker จริง** (skill/access missing) — ไม่แก้ root cause · ต้อง resource fix
- ❌ ไม่ pair กับ Time Box → session จะลื่นไถลเป็น 3-hour debate

## ✅ Pair with sister methods

Black Box เป็น **operating culture** ที่ enable methods อื่น:

- **Time-Box-Method** — Black Box ต้องใช้ time box enforcement (Rule 1)
- **Walkthrough-Approval** — Black Box คือ OS · Walkthrough คือ single event
- **Visitor-Pattern** — Black Box ทำงานทุก phase แต่ posture เปลี่ยน (Co-Designer ใน P2 · QA Sampling ใน P3 · Coach ใน P5)
- **50-Reports-Method** — Black Box session สำหรับ scope trade-off discussion

## 📊 Outcome signal (จาก field application)

- Discovery & FSD Sign-off cycle ลดได้ ~2 เดือนเทียบ baseline · เพราะ async review loop ที่เคย kill timeline ถูกแทนด้วย sync sessions (1 engagement archetype: B2B manufacturing ERP turnaround, 2022-2023)
- ทีม dev ไม่ "หยุดงานรอ" — เพราะ PO/PM หยิบ ambiguous task เอง
- Stakeholder trust สูงขึ้น — เห็น decision happen ในห้อง · ไม่ใช่ "รอ email"
- Generalized rule: **Bottleneck = waiting-for-one-person · ไม่ใช่ effort shortage**

## 🔗 Cross-References

- **Operating system pair:** `_methods/Walkthrough-Approval.md` (lines 60-66 — 3 cadence rules originated here)
- **Enforcement mechanism:** `_methods/Time-Box-Method.md` (time box = Black Box Rule 1)
- **Cross-phase posture:** `_methods/Visitor-Pattern.md` (Black Box applies all phases, persona changes)
- **Tactic pair:** `_methods/50-Reports-Method.md` (use in scope trade-off Black Box session)
- **Phase touchpoints:**
  - Phase 1 — `1.1-TOR-Ingestion/` (Black Box for clarification queue resolution)
  - Phase 3 — `3.2-Walkthrough-Approval/` (primary home)
  - Phase 4 — `4.3-UAT-Script-RTM/` (UAT defect triage via Black Box)

> **Evidence ref:** Pattern observed in B2B manufacturing ERP turnaround (2022-2023) — replaced async "Walk-through Review + 2-week email feedback + 3 rounds" with time-boxed sync sessions. Lesson: "Bottleneck ของงาน complex มักไม่ใช่ effort — แต่เป็นการรอข้อมูลจากคนคนเดียว". Owner workspace `01-Portfolio/Case-Studies/` retains full narrative (private).
