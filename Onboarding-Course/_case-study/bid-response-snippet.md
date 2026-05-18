# Bid Response — Vendor Alpha (winning bidder)

> **⚠️ SYNTHETIC** · เอกสาร bid response สมมติ · ใช้สำหรับสอน 3-layer detection ใน Lesson 2

---

## คำชี้แจง

เอกสารนี้เป็น excerpt จาก bid response ของ **Vendor Alpha** (consortium · synthetic) ที่ชนะการประกวดราคา · ใช้สำหรับการเรียนรู้ **Bid-Response Layer Detection** (WWS prompt 03)

**3 Layers ที่ต้องแยก:**
1. **TOR Layer** = สิ่งที่ลูกค้าระบุใน TOR (จาก `TOR-excerpt.md`)
2. **Bid Response Layer** = สิ่งที่ vendor สัญญาในการตอบ (เอกสารนี้)
3. **Contract Layer** = สิ่งที่เซ็นจริงในสัญญา (ปกติ = TOR + Bid + addenda)

**กฎ:** Contract > Bid > TOR (precedence) · ยกเว้นมี exception

---

## ส่วนที่ 1 · Executive Summary (Vendor Response)

Vendor Alpha (ประกอบด้วย Vendor Alpha Co., Ltd. · Sub-contractor Beta Co., Ltd. · และ Local System Integrator Gamma) ยินดีเสนอ Smart Library Information System (SLIS) **เกินกว่า** spec ที่ TOR กำหนด · ดังนี้:

### Highlights ของ Bid Response

- **Concurrent user capacity: 8,000** (TOR ระบุ ≥ 5,000)
- **Response time: ≤ 1.5 sec** (TOR ระบุ ≤ 2 sec)
- **Uptime: 99.9%** (TOR ระบุ ≥ 99.5%)
- **Warranty: 18 เดือน** (TOR ระบุ ≥ 12 เดือน)
- **Training scope: 350 ท่าน** (TOR ระบุ 30 trainers + 220 branches + 10 admins ≈ ~880 บรรณารักษ์ at branches + 10 admin = ~890 indirect · vendor over-promises here)

---

## ส่วนที่ 2 · Technical Approach

### 2.1 Infrastructure

**Vendor commitment:** Cloud platform · **AWS Bangkok region** (ap-southeast-7) · ทำงาน in-country 100%

> **⚠️ Delta vs TOR:** TOR ระบุ "เทียบเท่า AWS หรือผู้ให้บริการรายอื่นในประเทศไทย" — vendor lock เลย AWS · ไม่เป็น "เทียบเท่า" pattern · committee #4 (legal) อาจถามว่าทำไมไม่ comply กับ "เทียบเท่า"

### 2.2 Performance & Architecture

- **Microservices architecture** · 12 services
- **API Gateway:** Kong Gateway 3.5
- **Database:** PostgreSQL 15 (primary) + Redis cache + Elasticsearch (full-text search)
- **Mobile:** React Native (iOS + Android single codebase)
- **Web:** Next.js 14
- **Hardware:** Server spec **dual-socket · 96 cores · 768 GB RAM · 16TB NVMe** (TOR ระบุ "เทียบเท่า dual-socket · 64 cores · 512 GB RAM · 10TB NVMe SSD")

> **⚠️ Delta vs TOR:** Vendor over-provisions hardware (96 vs 64 cores · 768 vs 512 GB · 16 vs 10 TB) · committee #3 (finance) อาจถาม "ทำไม over-spec — overhead cost ใครรับ?"

### 2.3 Security

- ปฏิบัติตาม **พรบ.การรักษาความมั่นคงปลอดภัยไซเบอร์ พ.ศ. 2562** (TOR ระบุไว้แล้ว)
- ปฏิบัติตาม **PDPA 2562 (พรบ.คุ้มครองข้อมูลส่วนบุคคล)** (TOR ระบุ "พรบ. ที่เกี่ยวข้อง" — vendor ระบุชัด)
- Encryption: **AES-256 at rest · TLS 1.3 in transit · ISO 27001:2022 control mapping**
- Pen Test: **โดย 3rd-party certified · ทำ 2 รอบ (post-Phase 3 + post-Phase 4)**

> ✅ **Vendor specified** ที่ TOR ระบุไว้ vague — pattern: "vendor fills in TOR gap" — มักดี · แต่ committee #4 (legal) จะดูว่า specification ที่ vendor specify เกินกว่า TOR หรือไม่

### 2.4 Data Migration

- Migration จาก legacy system (Web 1.0 ปี 2552) · ใช้ ETL pipeline
- **Migration validation: 100% row count + sample 5% deep validation**
- **Cutover strategy: parallel run 2 weeks · then phased rollout (5 pilot branches → 50 → 220)**

> **⚠️ Delta vs TOR:** TOR ไม่ได้ระบุ migration approach · vendor proposed · กลายเป็น contract commitment เมื่อเซ็น

---

## ส่วนที่ 3 · Schedule & Milestones (Vendor Proposal)

| Vendor Milestone | TOR Milestone | Vendor proposed delivery | TOR required |
|---|---|---|---|
| V-M1 FSD acceptance | M1 | เดือนที่ 4 | เดือนที่ 5 |
| V-M2 Sprint 1-5 + first deployment | M2 | เดือนที่ 9 | เดือนที่ 10 |
| V-M3 Sprint 6-10 + Phase 1 PenTest | M3 | เดือนที่ 13 | เดือนที่ 14 |
| V-M4 Sprint 11-14 + UAT + Phase 2 PenTest | M4 | เดือนที่ 16 | เดือนที่ 17 |
| V-M5 Go-live + 1-mo stabilization | M5 | เดือนที่ 17 | เดือนที่ 18 |
| V-M6 Retention release | M6 | เดือนที่ 29 (18 mo warranty) | เดือนที่ 30 (12 mo warranty) |

> ✅ **Vendor commitments faster than TOR** · กลายเป็น contract commitment · committee จะ track ตามนี้ · ถ้า slip = vendor responsible
> ⚠️ **18 vs 12 month warranty** — vendor extended · committee #5 (user) จะชอบ · committee #3 (finance) จะถาม "cost include?"

---

## ส่วนที่ 4 · Liability & Warranty (Vendor)

### 4.1 Liability

Vendor Alpha ยอมรับ liability ตาม TOR · มี clarification:

- **Direct damage:** unlimited (per TOR "รับผิดชอบทุกประการ")
- **Indirect / consequential damage:** cap at contract value (vendor proposal · negotiable)
- **IP infringement claim:** vendor defend & indemnify · cap unlimited
- **Force majeure scope:** include cyber attack (state-sponsored) · pandemic · natural disaster · NOT include regulatory change

> ✅ **Vendor proposes liability cap** ที่ TOR ไม่มี · committee #4 (legal) จะ negotiate · ไม่แน่ใจว่าจะ accept

### 4.2 Warranty Coverage

ครอบคลุม:
- Bug fix (Severity 1-3) · response time per SLA
- Security patch (CVE critical/high · within 30 days)
- Performance tuning (if degradation > 20% baseline)
- Compatibility updates (mobile OS · browser)

ไม่ครอบคลุม:
- New feature requests (separate change order)
- Bug ที่เกิดจาก customer customization
- Hardware failure ที่อยู่เกิน manufacturer warranty

> **⚠️ Important for committee:** "ไม่ครอบคลุม" list ที่ TOR ไม่ได้ระบุ · committee จะ surface นี่ใน Phase 4 + 5

---

## ส่วนที่ 5 · IP Ownership

- **Source code · documentation:** ownership transfers to กระทรวง X on full payment (per TOR)
- **Vendor pre-existing tools** (e.g., Vendor Alpha proprietary ETL framework "AlphaETL"): **licensed to กระทรวง X for perpetual internal use · not transferable to 3rd party**
- **Open source components:** governed by their respective licenses (vendor provides full BOM)

> **⚠️ Delta vs TOR:** TOR ระบุ "เครื่องมือ" without distinction · vendor carves out "pre-existing tools" · committee #4 (legal) จะ debate ว่า "เครื่องมือ" ใน TOR หมายถึงแค่ project-developed หรือรวม pre-existing

---

## 📊 3-Layer Detection Summary (for Lesson 2)

| Item | TOR Layer | Bid Response Layer | Contract Layer | Who wins? |
|---|---|---|---|---|
| Concurrent users | ≥ 5,000 | 8,000 | 8,000 (vendor commit) | Vendor commit |
| Uptime | ≥ 99.5% | 99.9% | 99.9% | Vendor commit |
| Warranty | ≥ 12 เดือน | 18 เดือน | 18 เดือน | Vendor commit |
| Infrastructure | "เทียบเท่า AWS หรือผู้ให้บริการรายอื่น" | AWS Bangkok 100% | AWS Bangkok 100% | Vendor specified · narrower than TOR |
| Hardware spec | dual-socket · 64 cores · 512 GB · 10 TB | 96 cores · 768 GB · 16 TB | 96/768/16 | Vendor over-provisions |
| Schedule M5 | เดือนที่ 18 | เดือนที่ 17 | เดือนที่ 17 | Vendor commit (faster) |
| Force majeure | not specified | exclude regulatory change | TBD on contract negotiation | unsettled |
| IP "เครื่องมือ" | undefined | "pre-existing tools" exception | TBD | unsettled |
| Indirect damage liability | "ทุกประการ" (TOR) | cap at contract value | TBD | unsettled |

**Delta count:**
- ✅ Vendor commits exceeding TOR: 4 items (positive · contract amplifies)
- ⚠️ Vendor narrows/specifies vague TOR: 3 items (depends · committee will review)
- 🔴 Vendor carves out / opposes TOR: 3 items (negotiation needed · Phase 1.3 Compliance gap log)

---

**Next:** อ่าน [`acceptance-scenario.md`](acceptance-scenario.md) เพื่อเห็น Phase 4 acceptance meeting scenario
