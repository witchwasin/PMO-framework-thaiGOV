# Method: 50 Reports Method

> **Tagline:** "Data-driven req gathering — ขอ report เก่า 50 ฉบับ ดูจริงว่าใช้อะไร"
> **Status:** v0.3.3 (2026-05-16) — generic methodology · scope-boundary compliant

---

## 🎯 เมื่อไหร่ใช้

- หน่วยงานบอก "อยากได้ dashboard / report ใหม่" — แต่ไม่ชัดว่าใช้ทำอะไร
- มี legacy reporting system ที่ใช้กันอยู่
- ต้อง prioritize feature ของ MIS / BI / dashboard
- ตัดงาน "report เพื่อความสวย" ออกจาก scope โดยมี data backing
- Stakeholder ขอ feature เกินงบ → ต้อง defensible trade-off

## 💡 Why it works

- คน **say-what-they-think-they-want** ≠ คน **do-what-they-actually-need**
- รวบรวม report 50 ฉบับล่าสุดที่ user **เปิดดูจริง** (จาก access log) → reverse-engineer ว่าเขาใช้อะไร
- **Frequency × Recency × User-base** = real importance signal
- ใช้ argue กับ stakeholder ที่ขอ "feature ตามใจ" ได้ — เพราะมี **objective data backing**
- Trade-off defensible เมื่อ stakeholder เห็น data ของตัวเอง (ไม่ใช่ engineering opinion)

## 🔧 How to execute

### Step 1 — Collection (½-1 day)

- ขอ access log / download log ของ reporting system
- **ไม่ใช่ asking — ดู log จริง**
- Sample: 50 ฉบับล่าสุด หรือ top 50 by access count (rolling 90 days)

### Step 2 — Classification — by format (1 day)

จำแนกตาม **format** (ไม่ใช่ topic) เพราะ format = effort driver:

| Format | Effort signal | ตัวอย่าง |
|---|---|---|
| **PDF static** (pixel-perfect layout) | สูง (~5-7 manday/ฉบับ) | รายงานตามแบบฟอร์มราชการ |
| **Excel pivot** (data + filter) | กลาง (~1-2 manday/ฉบับ) | รายงานยอดขาย by sales/month |
| **Document text** (memo/summary) | ต่ำ (~0.5-1 manday/ฉบับ) | memo สรุปประชุม |
| **Dashboard** (live data) | สูง (one-time แต่ reusable) | KPI board |

### Step 3 — Variable grouping (½ day)

วิเคราะห์ Excel reports → identify **dataset overlap**:
- ถ้า 10-15 ฉบับใช้ dataset เดียวกัน แค่ filter ต่าง (by month / by salesperson / by SKU) → **reduce เป็น 1 report + filter parameter**
- Effort lift: 10-15 reports → 1 effort

### Step 4 — Trade-off proposal table (½ day prep)

สร้าง breakdown table:

| Item | Count | Effort/item | Subtotal | Action |
|---|---|---|---|---|
| PDF static | 17 | 6 md | 102 md | **Sunset** — export จาก Excel แล้ว print เอง |
| Excel pivot (dedup) | 14 → 1 | 1.5 md | 1.5 md | Merge with filter |
| Excel unique | 8 | 1.5 md | 12 md | Build |
| Document text | 11 | 1 md | 11 md | Build |
| **Total** | 50 | — | **~30 md** (vs ~144 md ถ้ารับเดิม) | **ลด 100+ mandays** |

### Step 5 — Stakeholder meeting (1 hr)

- เข้า meeting พร้อม breakdown table + access log evidence
- Propose: **"ส่ง 50 reports ครบ แต่ optimize format"**
- ตัด PDF static → "data เดียวกัน · ลูกค้า control format เอง"
- Merge Excel → 1 + filter

**Key:** ลูกค้า approve เพราะเห็น **data ของตัวเอง** ว่า PDF report ที่ขอตามกระแสไม่ได้ถูกเปิดอ่านจริง — ไม่ใช่เพราะ engineering opinion

## ⚠️ Anti-patterns

- ❌ ใช้กับระบบใหม่ที่ไม่มี usage history — ไม่มี data
- ❌ ใช้กับ **political report** (ที่ user ไม่เปิดดูแต่ต้องมีตามนโยบาย / สตง. / audit trail) — ตัดผิด จะ violate compliance
- ❌ Confuse **"open"** กับ **"use"** — log บอกแค่ access · ต้องคู่กับ user interview แบบ spot check
- ❌ เข้าประชุม "มือเปล่า" + argue ด้วย engineering reason — จะ lose
- ❌ Propose ตัดทิ้งทั้งหมด — ลูกค้าจะ defensive · ต้อง propose "still deliver 50 · optimize format"

## ✅ Generalized rule

**"ก่อนคุยกับลูกค้า เอา data analyze ก่อน"** — trade-off ใน gov/enterprise IT จะ defensible ได้ก็ต่อเมื่อมี **objective data backing**

→ ปรับใช้กับ scope decision อื่นๆ ที่ไม่ใช่ report — เช่น integration endpoint count · user role permission · audit trail granularity

## 📊 Outcome signal (จาก field application)

- ลดงบ ~100+ mandays (≈ 40% ของ report sub-budget · ≈ 17% ของ total project budget)
- Customer satisfaction ไม่ลด (ยังได้ครบ 50 ตามที่ขอ)
- Method generalize: ตั้งแต่ engagement นั้น → กลายเป็น default tactic ของผู้ใช้ method ก่อนทุก scope meeting (1 engagement archetype: B2B manufacturing ERP turnaround, 2022-2023)

## 🔗 Cross-References

- Phase 1: `1.1-TOR-Ingestion/` (validate stated req)
- Phase 1: `1.2-RTM/` (priority validation with data backing)
- Phase 2: `2.3-Resource-Plan/` (data-driven sizing)
- Phase 5: `5.2-Lessons-Learned-AI-KB/` (input to KB about real usage patterns)

> **Evidence ref:** Field-tested in B2B manufacturing ERP turnaround (PIP-status engagement, 2022-2023). Owner workspace `01-Portfolio/Case-Studies/` retains full narrative (private).
