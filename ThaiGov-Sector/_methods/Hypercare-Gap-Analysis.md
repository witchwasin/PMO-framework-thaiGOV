# Method: Hypercare Gap Analysis

> **Tagline:** "อ่านสัญญาให้ครบ 2 ฝั่ง — gap ของ hypercare = potential margin loss"
> **Status:** v0.3.4 (2026-05-16) — generic methodology · scope-boundary compliant

---

## 🎯 เมื่อไหร่ใช้

- ก่อนเซ็นสัญญา (Phase 1) — ตรวจ warranty/hypercare clause ก่อน commit
- ระหว่าง Phase 5 Closure & Hypercare — verify ว่า contract coverage = customer expectation
- ทุกครั้งที่ project มี **2 layer ของ contract** (เช่น Customer ↔ Vendor + Vendor ↔ Subcontractor/Partner) — gap ระหว่าง 2 ชั้นนี้คือ risk
- ก่อนรับ project ที่มี long-tail warranty (1+ ปี) — กระทบ margin ระยะยาว
- เมื่อลูกค้าเริ่มถาม "ของฟรีหลัง hypercare ครอบคลุมอะไรบ้าง" → indicator ว่ามี expectation gap

## 💡 Why it works

- **Contract มี 2 ฝั่งเสมอ** ใน B2B/gov project — สัญญาฝั่งลูกค้า vs สัญญาฝั่ง partner/subcontractor
- Customer-facing สัญญา มัก commit สูง (เช่น hypercare 6 เดือน) เพราะลูกค้าต่อรองได้
- Vendor-side / partner สัญญา มัก commit ต่ำ (เช่น hypercare 3 เดือน) เพราะตัด cost
- **Gap = ส่วนต่างที่บริษัทต้องแบกเอง** = potential loss
- 5-dim coverage check (warranty period · response time SLA · on-site visits · spare parts · training refresh) เป็น standard template ครอบ gap ทุกแบบ
- การ surface gap **ก่อน** เกิด = re-negotiate ได้ · **หลัง** = แบกเอง

## 🔧 How to execute

### Step 1 — Extract warranty/hypercare clauses (45-60 min)

- อ่านทุก section ที่กล่าวถึง **warranty / รับประกัน / hypercare / SLA / support** ใน 2 สัญญา
- Quote exact text — ห้าม paraphrase (legal language)
- ใส่ใน `warranty-scope.yaml` (template ใน `_shared/templates/` หรือ component 5.1.5)

### Step 1.6 — Subscription/SaaS 6-dim variant (v0.8.0 add per FT#3 I-044) 🆕

**When applicable:** Pure software licensing / SaaS subscription / multi-year recurring contracts.

| Dim | One-time variant | Subscription variant |
|---|---|---|
| 1 | Warranty period | License period + auto-renewal terms |
| 2 | Response SLA | Vendor SLA + Reseller SLA (2 layers) |
| 3 | On-site visits | License audit cadence (annual typical) |
| 4 | Spare parts | **Vendor sunset insurance** (replacement if EOL during term) |
| 5 | Training refresh | Training included in subscription? |
| **6 (NEW)** | — | **Price escalation cap + renewal pricing terms** |

**Key Dim 6 risks (subscription-specific):**
- Annual auto-escalation 8-12% unless capped (recommend CPI+5%)
- Tier change mid-contract (vendor pushes Premium)
- Discount expiry at renewal
- License audit kick-back → retroactive true-up fee

**Dim 4 sunset insurance**: vendor EOL must trigger comparable replacement + 60-day data export · no data hostage.

**3 mandatory clarification queue items at bid time:**
1. Annual escalation cap (CPI+5%)
2. Tier-lock guarantee
3. License audit dispute mechanism

> **Origin:** FT#3 L-053 + I-044 — Cybersec Licensing 3-year subscription · 5-dim assumed one-time · subscription needed 6th dim for renewal pricing teeth.

### Step 1.5 — Hardware archetype 5-dim refinement (v0.7.0 add per FT#2 I-043) 🆕

**When applicable:** Hardware-intensive projects (IoT · surveillance · kiosk · etc.) — typical signal: multi-site deployment + physical hardware procurement.

**Refined 5-dim template for hardware archetype:**

| Dimension | Hardware-specific sub-dimension | Cost driver |
|---|---|---|
| 1 Warranty period | (standard) | Predictable |
| 2 Response SLA | + Travel-to-site time component | Geographic distribution |
| 3 On-site visits | + Multi-site travel logistics (L-049) | Province count × visits |
| **4a Spare parts INVENTORY** | Maintain X% buffer in agency stock | Upfront purchase + storage |
| **4b Spare parts REPLACEMENT** | Replace failed units (vendor cost) | Failure rate × hardware unit cost |
| 5 Training refresh | + Multi-province training rotation | Provinces × refresh frequency |

**Key refinement (per L-048 + L-049 from FT#2):**

Original "Dim 4 Spare parts / replacement" was treated as single dimension. Hardware reality has TWO economic mechanisms:
- **4a Inventory buffer** — vendor sells, agency stocks (upfront cost · for fast replacement SLA)
- **4b Per-unit replacement** — vendor replaces under warranty (recurring cost · depends on failure rate)

Bid pricing implication: vendors often forget 4a (inventory buffer) in initial bid · later requested by agency as "we need stock for 4hr replacement SLA" · vendor margin loss.

> **Origin:** FT#2 hardware 5-dim run on Smart Traffic IoT (200 cameras · 50 edge servers across 4 provinces).

### Step 2 — Build 2-column gap matrix

| Dimension | Customer-facing (TOR/contract) | Vendor/Partner side | Gap |
|---|---|---|---|
| **Duration** | e.g., 12 months | e.g., 3 months | **9 months** ที่บริษัทต้องแบก |
| **Response time SLA** | 4 hr critical | 8 hr critical | Vendor ไม่ทันมาตรฐานลูกค้า |
| **On-site visits** | unlimited | 4 visits/year | ค่าเดินทางเกิน 4 ครั้ง บริษัทจ่าย |
| **Spare parts** | included | not included | Hardware replacement cost |
| **Training refresh** | annual | one-time post-Go-Live | Refresh sessions บริษัทจ่าย |

### Step 3 — Quantify financial exposure

- คำนวณ cost ของแต่ละ gap dimension × duration
- Roll-up เป็น total potential loss
- ระบุ **trigger condition** (เมื่อไหร่ที่ loss จะเกิด — เช่น "ถ้าลูกค้าเรียก > 4 on-site")
- Severity classification:
  - 🔴 Blocker — loss > 30% margin หรือ >X บาท
  - 🟠 Major — loss 10-30% margin
  - 🟡 Minor — loss <10% margin
  - ⚪ Informational — gap แต่ likelihood ต่ำ

### Step 4 — Surface gap + Action plan

ทุก gap ต้องมี action 1 ใน 3:

| Action | When to use |
|---|---|
| **Re-negotiate vendor/partner** | gap ที่ vendor ขยายได้ (ใส่ใน contract amendment) — ทำใน Phase 1 ดีกว่า Phase 5 |
| **Buffer ใน pricing** | gap ที่ vendor ไม่ขยายให้ — bake cost เข้า project price |
| **Limit customer scope** | gap ที่ลูกค้าต่อรองได้ — clarify expectation ใน MOM/clarification queue |

### Step 5 — Customer briefing (ถ้ามี ambiguous item)

- เตรียม deck **ก่อน** เริ่ม hypercare period
- Cover: what's in / what's out / how to request out-of-scope (CR process)
- ห้ามรอลูกค้าถามแล้วค่อย explain → trust ลดลง
- Use Walkthrough Approval method สำหรับ briefing นี้ (90 min · sign-off ของ scope ในห้อง)

### Step 6 — Document + monitor

- `warranty-gap-report.md` ใน `<engagement>/05-Hypercare/`
- `oos-requests.md` log ทุก out-of-scope request พร้อม disposition
- Review monthly during hypercare → detect emerging gaps early

## ⚠️ Anti-patterns

- ❌ **อ่านเฉพาะสัญญาฝั่งลูกค้า** — miss ครึ่งของ risk picture
- ❌ Wait ให้ hypercare เริ่มก่อนค่อยตรวจ — re-negotiate ไม่ทันแล้ว
- ❌ Surface gap แบบ blame ("vendor ไม่ครอบ") — vendor defensive · re-negotiate ยาก
- ❌ Buffer ทุก gap เข้า pricing โดยไม่ negotiate vendor ก่อน — แพ้ competitive bid
- ❌ Verbal explanation กับลูกค้าเรื่อง scope — ไม่มี paper trail · ลูกค้าลืม · ทะเลาะภายหลัง
- ❌ Treat warranty = unlimited support — ตัด margin · ทำให้บริษัทไม่อยากรับ gov project
- ❌ Ignore "ambiguous items" (เช่น "performance tuning") — เป็น gap ที่ใหญ่ที่สุดเสมอ

## 🔄 2-tier governance run (v0.6.0 add per Field Test #1 L-024 + I-031)

**When project is fund-supported (กองทุน / DE Fund / สสส. / สกสว. / etc.):**

Run Hypercare-Gap-Analysis **TWICE** — once per contract layer:

### Run 1: Vendor-to-Agency contract (operational tier)
- Compare TOR + Agency-Vendor contract (typical D001/D003 pair)
- Standard 5-dim check (see template below)
- Focus: vendor margin exposure · payment trigger · technical maintenance

### Run 2: Fund-to-Agency contract (funding tier · per L-005 2-tier governance)
- Compare TOR + Fund-Agency contract (typical D002 funding agreement)
- 5-dim check focuses on **agency** exposure (not vendor):
  - Duration: fund reporting period vs project hypercare period
  - Response SLA: fund question response time
  - Visit equivalent: fund audit visit frequency
  - "Spare parts": disbursement schedule adherence
  - Training equivalent: fund regulation refresher / compliance reports

### Why 2 runs

DITP (operational tier) is SANDWICHED between Fund (funding tier) + Vendor (vendor tier). Each layer has different gap exposure:
- Layer 2 gap = vendor margin risk (vendor takes the hit if SLA gap exists)
- Layer 1 gap = agency margin risk (DITP takes the hit if fund-to-agency gap exists)

Running once = missing half the risk picture. Per L-024 from Field Test #1.

---

## ☁️ SaaS / Cloud variant (v0.6.0 add per L-025 + I-032)

**When project is software-only Cloud deployment (typical Thai gov modern IT):**

Replace `Dim 4: Spare parts / replacement` with `Dim 4-SaaS: Cloud hosting cost`:

| Dimension | Hardware variant | SaaS variant |
|---|---|---|
| 1 | Warranty period duration | (same) |
| 2 | Response time SLA | (same) |
| 3 | On-site visits | **Less critical** — replace with "Remote support hours" |
| **4** | **Spare parts / replacement** | **Cloud hosting cost passthrough** |
| 5 | Training refresh | (same) |

**Cloud hosting cost specific risks:**
- Provider pricing changes (AWS/GCP rate hikes mid-warranty)
- Egress cost spikes (if integration volume grows)
- Region migration cost (if regulatory residency requirements shift)
- Reserved-instance commitment expiration (if Reserved Instances were assumed pre-bid)

**Bid-pricing implication:** Software vendors often under-price hypercare because spare-parts dimension feels N/A. SaaS variant correctly captures cloud-cost dimension which IS the analog risk.

---

## ✅ 5-dimension standard template

ตรวจ gap ทุก project ขั้นต่ำ 5 มิตินี้:

1. **Warranty / Hypercare period** (duration)
2. **Response time SLA** (critical / major / minor)
3. **On-site / remote support** (visits per period)
4. **Spare parts / replacement** (hardware coverage)
5. **Training refresh** (post-Go-Live knowledge transfer)

→ เพิ่มมิติเฉพาะ project ตามความเหมาะสม (data migration · third-party integration · custom feature)

## 📊 Outcome signal (จาก field application)

- Detected 3-month coverage gap between customer-side (6mo) vs partner-side (3mo) → re-negotiated partner extension → prevented ~$$ margin loss (1 engagement archetype: B2B manufacturing ERP turnaround, 2022-2023)
- Skill carries across engagement — "อ่านสัญญาเป็น = ป้องกัน loss ก่อนเกิด"
- Customer trust สูงขึ้นเมื่อ briefing ก่อน hypercare เริ่ม (vs reactive explanation หลังลูกค้าถาม)

## 🔗 Cross-References

- **Primary home (Phase 5):**
  - `Phase-5-Closure-Hypercare/5.1-Hypercare-Gap-Analysis/README.md` (component overview)
  - `Phase-5-Closure-Hypercare/5.1-Hypercare-Gap-Analysis/5.1.5-Warranty-Gap-Analysis.md` (sub-task with full procedure)
- **Phase 1 application:**
  - `Phase-1-Pre-Project-TOR-Decoding/1.3-Compliance-Checklist/` (warranty clause review ก่อนเซ็น)
- **Phase 2 application:**
  - `Phase-2-Master-Planning/2.3-Resource-Plan/` (bake gap cost into pricing)
- **Research source:**
  - `../Research/2026-05-16_GovTech-PMO-Repo-5Phase-Structure-Research.md` (lines 239-251 — 5-dim gap template)
- **Templates:**
  - `_shared/templates/` — `warranty-scope.yaml.tmpl` (to be added)

> **Evidence ref:** Field-applied in B2B manufacturing ERP turnaround (2022-2023) — detected 3-month gap between customer-side and partner-side hypercare commitments · re-negotiated partner extension before loss materialized. Owner workspace `01-Portfolio/Case-Studies/` retains full narrative (private).
