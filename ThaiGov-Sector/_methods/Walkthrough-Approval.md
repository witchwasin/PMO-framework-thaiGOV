# Method: Walkthrough Approval

> **Tagline:** "Time-boxed black-box walkthrough — get approval in one room"
> **Status:** v0.3.3 (2026-05-16) — generic methodology · scope-boundary compliant

---

## 🎯 เมื่อไหร่ใช้

- มี deliverable ที่ stakeholder ต้อง approve แต่ดึงเรื่องนาน
- Formal sign-off mode: Phase 3 design review · Phase 4 UAT sign-off · ตรวจรับ
- เมื่อ committee approve มี > 5 คน
- เมื่อ feedback มาแบบไม่จบ — ต้อง force decision
- Project ที่ payment trigger ผูกกับ milestone sign-off (cashflow stake)

## 💡 Why it works

- การให้ approve **แบบลายลักษณ์อักษร offline** = ดึงนาน + feedback ไม่จบ + infinite review loop
- การ walkthrough ใน room + time-box = **force focus + force decision**
- **"Black-box" framing** = presenter ไม่ defend / ไม่ argue ระหว่าง walk → stakeholder feel heard + feedback raw
- หลัง walk จบ → categorize feedback in room + ขอ sign-off ก่อนออกจากห้อง = no async feedback loop

## 🔧 How to execute

### Day -3 — Pre-walkthrough prep (1 วัน)

- Artifact ที่จะ walk = **1 ชิ้นชัด** (FSD section / sprint demo / UAT script result)
- Stakeholder list: confirm ว่าทุกคนที่มี **approval authority ต้องอยู่ในห้อง** (Sponsor + BA lead + Tech Lead ฝั่งลูกค้า)
- ถ้าใครขาด → **reschedule, ไม่ proceed**
- Send agenda + artifact 24 ชม. ล่วงหน้า · พร้อม sign-off form blank

### Day 0 — The Walk (90 นาที time-box)

| เวลา | กิจกรรม | Rule |
|---|---|---|
| 10 min | Context recap (อยู่ใน plan ไหน · milestone นี้คืออะไร) | — |
| 45 min | Walk artifact end-to-end | **ไม่หยุด** · ห้าม defend / argue ระหว่าง walk |
| 20 min | Feedback collection (sticky / form) | ทุกคนเขียน · ไม่พูดแทรก · presenter ไม่ defend |
| 15 min | Categorize feedback ในห้อง | must-fix / nice-to-have / out-of-scope |

**Decision on the spot:** approve / approve-with-condition / re-walk in 1 week

### Day 0 — Post-walk (ภายใน 4 ชม.)

- **เซ็น sign-off form ก่อน stakeholder ออกจากห้อง** (digital หรือ wet ink)
- เขียน MOM ภายใน 4 ชม. (target: same business day) · distribute
- Must-fix list → enter ticket system immediately with owner + due date
- Nice-to-have → backlog
- Out-of-scope → charge change request (formal CR)

## ⚠️ Anti-patterns

- ❌ Walk ที่ไม่มี artifact concrete (เป็น discussion ลอย) — ไม่ work
- ❌ Stakeholder ไม่มี approval authority — ตัดสินใจไม่ได้
- ❌ Time-box เกิน 2 ชม. — energy หมด · decision quality drop
- ❌ Allow **asynchronous feedback** หลัง walk — กลับสู่ infinite loop · pure regression
- ❌ Presenter **defend ระหว่าง walk** — stakeholder จะหยุดให้ raw feedback
- ❌ "Walk-through Review" แบบ 2-hour-sit-listen + email feedback 2 weeks · 3 rounds — pattern ที่ kill timeline ของ gov/enterprise projects

## ✅ Pair with "Black Box" cadence

Walkthrough = single event · "Black Box" = the operating system รอบ Walkthrough:

- **Time-box review** · ที่เหลือเข้า backlog (ไม่ว่า reviewer อยากเพิ่มแค่ไหน)
- **PO/PM เข้าไปรับ task คลุมเครือสุดเอง** · ไม่ส่งกลับเป็น "ขอข้อมูลเพิ่ม" (ตัด round-trip)
- **ลบ "Owner คนเดียว"** · ทุกคนเข้า session พร้อมกัน · ไม่มีรอ async

## 📊 Outcome signal (จาก field application)

- Discovery & FSD Sign-off cycle ลดได้ ~2 เดือนเทียบ baseline (1 engagement archetype: B2B manufacturing ERP turnaround, 2022-2023)
- 6-milestone sign-off rhythm = payment trigger predictable → cashflow ของบริษัทผู้ส่งมอบรักษาได้
- Stakeholder trust สูงขึ้น (เห็น progress + decision ทุก 4-6 สัปดาห์)

## 🔗 Cross-References

- Phase 3: `3.2-Walkthrough-Approval/` (primary home)
- Phase 4: `4.3-UAT-Script-RTM/` (UAT sign-off variant)
- Phase 4: `4.x-Sign-Off-cadence/` (6-milestone rhythm = baseline สำหรับ Thai gov + B2B enterprise)

> **Evidence ref:** Field-tested as 6-milestone sign-off cadence in B2B manufacturing ERP turnaround (2022-2023, 230+ mandays scope). Owner workspace `01-Portfolio/Case-Studies/` retains full narrative (private).
