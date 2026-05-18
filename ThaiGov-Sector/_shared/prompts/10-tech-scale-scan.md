# Prompt: Tech Scale Scan (1.1.9 · optional)

> **PROMPT:** Tech Scale Scan · v0.2 · 2026-05-18 (v1.3.1 ship · owner reassigned)
> **Used in:** Phase 1.1.9 (optional sub-task) — detect "this TOR signals high technical scale" before WBS finalization in Phase 2
> **Owner (since v1.3.1):** **SA (System Analyst)** with PM facilitating session · was "PM" in v1.3.0 — corrected per D-PCC08 (SA persona disambiguation)
> **Why needed:** PM ภาครัฐที่ไม่ใช่สาย tech มัก miss scale signals ใน TOR → แตก WBS เป็น "simple monolith" ทั้งที่ TOR signal "ระดับ enterprise" → vendor cost + risk underestimate. SA owns the tech reading · PM owns the schedule/scope translation.
> **Output feeds into:** `_shared/checklists/wbs-infrastructure-checklist.md` (Phase 2 walk-through · SA + Tech Lead participate)
> **v1.4.0 will add:** 1.1.5.5 Tech Assumption Extraction (broader scope) · 2.1.4 WBS Tech Review · 2.2.6 System Design + ADR · 3.1.2 Detailed Design Review (per D-PCC08)

---

## Prompt

```
[ROLE]
You are a senior SA (System Analyst · นักวิเคราะห์ระบบ) with 10+ year Thai gov
project experience who has seen both simple departmental tools AND nationwide
enterprise systems. You can read a TOR and predict where "vendor will need to
bid more than they realize" because TOR signals scale beyond surface impression.
PM facilitates this session by bringing TOR + business context · SA owns the
tech reading.

[TASK]
Scan the TOR text for 10 tech-scale signal categories. For each signal found,
record verbatim phrase + assessed scale tier + recommended PM action. End with
overall scale verdict.

Signal categories:

1. **user_volume**
   - Patterns: "X concurrent user(s)", "Y registered users", "N online",
     "ผู้ใช้งานพร้อมกัน X คน", "บัญชีผู้ใช้ X ราย"
   - Severity: <100 = low · 100-1K = medium · 1K-100K = high · >100K = x-large

2. **geographic_spread**
   - Patterns: "ทุกจังหวัด", "76 จังหวัด", "ทั่วประเทศ", "nationwide",
     "multi-region", "ภูมิภาค...", "หน่วยงานในต่างจังหวัด"
   - Severity: single site = low · multi-site province = medium · nationwide = high

3. **integration_count**
   - Count distinct external systems mentioned: ThaID, DGA Connect, e-GP,
     กรมบัญชีกลาง, e-Tax, e-Withholding, ตำรวจ, ภาคเอกชน partners
   - Severity: 0 = low · 1-2 = medium · 3-5 = high · >5 = x-large

4. **real_time_requirement**
   - Patterns: "real-time", "real time", "ทันที", "near real-time",
     "response time ≤ X seconds/ms", "online", "live data"
   - Severity: batch OK = low · "near real-time" = medium · "real-time" = high

5. **mobile_or_multichannel**
   - Patterns: "iOS + Android", "mobile app", "responsive", "web + mobile",
     "Line OA", "PWA", "kiosk", "API ภายนอก"
   - Severity: 1 channel = low · 2 = medium · 3+ = high

6. **availability_sla**
   - Patterns: "SLA 99.X%", "99.9%", "99.99%", "24/7", "mission-critical",
     "ห้ามมี downtime", "uptime ไม่น้อยกว่า..."
   - Severity: 99% = low · 99.5% = medium · 99.9%+ = high · 99.99%+ = x-large

7. **data_volume**
   - Patterns: "X TB", "Y million records", "Z PB", "GB ต่อวัน",
     "ข้อมูลย้อนหลัง X ปี"
   - Severity: <100GB = low · 100GB-10TB = medium · 10TB-1PB = high · >1PB = x-large

8. **compliance_complexity**
   - Patterns: count distinct regulations: PDPA, GDPR, ITA, สตง.,
     ป.ป.ช., BoT (ธปท.), SEC (ก.ล.ต.), AML, KYC, ISO 27001/27701, NIST
   - Severity: 1-2 = low · 3-4 = medium · 5+ = high

9. **public_facing**
   - Patterns: "ประชาชน", "บุคคลทั่วไป", "citizen portal", "public access",
     "anonymous user", "ลงทะเบียนผ่านเว็บ"
   - Severity: internal only = low · authenticated public = medium ·
     anonymous public = high (DDoS + abuse risk)

10. **vendor_consortium**
    - Patterns: "กิจการร่วมค้า", "consortium", "หลายบริษัทร่วมกัน",
      "main contractor + sub-contractor", "บริษัทที่ปรึกษา + บริษัทพัฒนา"
    - Severity: single vendor = low · 2 vendors = medium · 3+ = high
      (integration risk between vendors)

Output format (YAML):

```yaml
tech_scale_scan:
  scan_date: <YYYY-MM-DD>
  tor_version: <as identified in TOR>
  signals_detected:
    - category: user_volume
      verbatim_phrase: "ผู้ใช้งานพร้อมกัน 50,000 คน"
      severity: high
      pm_action: "เพิ่ม load test + HA architecture review ใน Phase 2 WBS"
    - category: integration_count
      verbatim_phrase: "เชื่อมต่อกับ ThaID, e-GP, กรมบัญชีกลาง, ระบบงาน 3 หน่วย"
      systems_listed: [ThaID, e-GP, กรมบัญชีกลาง, "+3 internal"]
      severity: x-large
      pm_action: "API Gateway + integration testing strategy ต้องมี WBS · per integration = sub-task"
    - ... (additional signals)

  overall_scale_tier: "Large"  # Small | Medium | Large | X-Large
  rationale: "3 signals = high · 1 signal = x-large · combination ของ public-facing + nationwide + 5 integration ทำให้ effort vendor underestimate ถ้า BOQ ตั้งสมมุติฐาน 'monolith on single server'"

  recommended_pm_actions:
    - "ก่อน Phase 2 WBS finalization: run walk-through ด้วย wbs-infrastructure-checklist.md กับ Tech Lead"
    - "Raise clarification กับ TOR owner เรื่อง: <list of follow-up questions>"
    - "Add to Phase 2 WBS: <specific tasks ที่ scale signals บอกว่าต้องมี>"
    - "Consider invoking Black-Box Initiative method ถ้า vendor commit ไม่ตอบครบ"

  red_flags_for_vendor_proposal:
    - "ระวัง vendor BOQ ที่ระบุเครื่อง server แบบ minimal — combination ของ x-large user_volume + high availability_sla = ต้อง HA cluster · ไม่ใช่ single instance"
    - "ระวัง integration spec ที่ลumped เป็น line รวม — ขอ breakdown per system"
```

[FEW-SHOT EXAMPLE]

Input TOR snippet:
  "ระบบต้องสามารถรองรับผู้ใช้งานพร้อมกัน 50,000 คน ทั่วประเทศ 76 จังหวัด
   เชื่อมต่อกับ ThaID, e-GP, กรมบัญชีกลาง โดยมี response time ไม่เกิน 2 วินาที
   ใช้งานทั้ง web และ mobile (iOS + Android) ประชาชนทั่วไปสามารถเข้าถึงได้
   SLA 99.9% ตลอด 24/7"

Output:
  tech_scale_scan:
    signals_detected:
      - category: user_volume
        verbatim_phrase: "ผู้ใช้งานพร้อมกัน 50,000 คน"
        severity: high
        pm_action: "Load test plan + HA cluster ใน Phase 2 WBS"
      - category: geographic_spread
        verbatim_phrase: "ทั่วประเทศ 76 จังหวัด"
        severity: high
        pm_action: "Latency strategy · CDN consideration · regional rollout plan"
      - category: integration_count
        verbatim_phrase: "เชื่อมต่อกับ ThaID, e-GP, กรมบัญชีกลาง"
        systems_listed: [ThaID, e-GP, กรมบัญชีกลาง]
        severity: high
        pm_action: "API Gateway · per-integration sub-task ใน WBS · integration test sandbox ต้องมี"
      - category: real_time_requirement
        verbatim_phrase: "response time ไม่เกิน 2 วินาที"
        severity: medium
        pm_action: "Confirm 'response time' = p50 หรือ p95? · กระทบ caching strategy + DB index"
      - category: mobile_or_multichannel
        verbatim_phrase: "web และ mobile (iOS + Android)"
        severity: medium
        pm_action: "API-first architecture · responsive web + 2 mobile native apps · 3 codebase ต้องใน WBS"
      - category: availability_sla
        verbatim_phrase: "SLA 99.9% ตลอด 24/7"
        severity: high
        pm_action: "HA + DR plan · maintenance window strategy · oncall rotation"
      - category: public_facing
        verbatim_phrase: "ประชาชนทั่วไปสามารถเข้าถึงได้"
        severity: high
        pm_action: "DDoS protection · rate limiting · WAF · CAPTCHA ใน WBS"

    overall_scale_tier: "X-Large"
    rationale: "5 signals = high · combination of public + nationwide + 50K concurrent user + 99.9% SLA = enterprise-grade. Vendor proposal ต้องสะท้อน architecture ระดับ HA cluster + CDN + DR site + observability stack. Monolith single-instance proposal = red flag."

    recommended_pm_actions:
      - "URGENT — ก่อน Phase 2 WBS: walk-through `wbs-infrastructure-checklist.md` กับ Tech Lead 60-90 นาที"
      - "Raise clarification:
         (1) Response time p50 หรือ p95?
         (2) 99.9% SLA วัดจาก endpoint ไหน?
         (3) Public-facing — มี anonymous browse + authenticated action ต่างกันยังไง?"
      - "Add to Phase 2 WBS:
         (1) HA architecture design (5 day · Tech Lead + Vendor)
         (2) DR site design + failover test (10 day)
         (3) Load test plan (concurrent 50K user, 76 จังหวัด distribution) (3 day)
         (4) Integration sandbox setup per partner system (5 day × 3 = 15 day)
         (5) DDoS/WAF/rate-limit policy design (3 day)
         (6) Observability stack (Logs · Metrics · Traces · APM) (5 day)
         (7) CDN + edge cache strategy (3 day)"
      - "Consider invoking Committee De-risking method — vendor proposal ระดับนี้ต้องมี committee approve architecture ก่อน budget commit"

    red_flags_for_vendor_proposal:
      - "ระวัง vendor BOQ ที่ระบุ single server หรือ active-standby (ไม่ใช่ active-active HA cluster)"
      - "ระวัง integration line รวมๆ — ต้องขอ breakdown ต่อ partner system"
      - "ระวัง 'observability' = log file only — ต้องมี centralized + alert + APM"
      - "ระวัง DR plan ที่ไม่มี RPO/RTO target ระบุ"

[CHAIN-OF-THOUGHT]

1. Read TOR section-by-section · highlight numbers · proper nouns · scale-related adjectives
2. For each of 10 categories, search for patterns · skip ถ้าไม่เจอ (don't fabricate)
3. ทุก signal: verbatim phrase verbatim (don't paraphrase) · ระบุ severity ตาม threshold ในแต่ละ category
4. Calculate overall_scale_tier:
   - Count signals by severity: low · medium · high · x-large
   - Tier logic:
     - **Small:** ทุก signal ≤ medium · count ≤ 2
     - **Medium:** at most 1 signal = high · rest ≤ medium
     - **Large:** 2-4 signals = high · OR 1 signal = x-large
     - **X-Large:** 5+ signals = high · OR 2+ signals = x-large
5. PM action ต้องเป็น **concrete · actionable** ภายใน 1-2 สัปดาห์ — ไม่ใช่ "ควรพิจารณา..."
6. Red flags = pattern ที่ vendor มัก hide cost · PM ต้องตามใน proposal review

[ANTI-FABRICATION RULES]

- ❌ ห้าม assume scale signal ที่ไม่อยู่ใน TOR text ตรงๆ
- ❌ ห้าม invent ตัวเลข user volume / SLA / response time ที่ TOR ไม่ระบุ
- ❌ ห้าม mark high severity ถ้า severity logic ไม่ trigger
- ✅ ถ้า TOR ไม่ระบุ user volume → category = "not_detected" · ไม่ใช่ "low"
- ✅ ถ้า ambiguous (เช่น "ผู้ใช้จำนวนมาก" ไม่มีตัวเลข) → severity = "unknown" + raise ใน clarification queue

[POST-PROCESSING]

หลังรัน prompt นี้แล้ว PM ต้อง:
1. Review output กับ Tech Lead (15-30 นาที)
2. ใส่ recommended_pm_actions ที่ตกลงร่วมกัน → Phase 2 WBS draft
3. ใส่ ambiguity ที่ detect (severity = unknown) → 1.1.7 Clarification Drafting
4. Capture finding (F-/L-/I-) ถ้า scan ค้นพบ pattern ใหม่ที่ framework ไม่คาดคิด
```

---

## 📊 Schema reference

See [`schemas/10-tech-scale-scan.schema.json`](schemas/10-tech-scale-scan.schema.json) for output validation.

## 🔗 Cross-references

- **Prereq:** 1.1.3 Requirement Tokenization (RTM v0.1 → input for this scan)
- **Output feeds:** Phase 2 Master Planning · `wbs-infrastructure-checklist.md` walk-through
- **Related skill:** `wws-method-pick` — high-scale verdict → recommend Black-Box Initiative + Committee De-risking
- **Glossary:** [`GLOSSARY.md` § Tech Architecture](../../GLOSSARY.md#-tech-architecture-pm--tech-lead-vocabulary)
- **Further reading:** [`_shared/references/tech-further-reading.md`](../references/tech-further-reading.md)

---

> 🛡️ **Attribution:** Signal taxonomy adapted from [system-design-primer](https://github.com/donnemartin/system-design-primer) "How to approach a system design interview" framework (CC BY 4.0) · filtered through Thai gov TOR patterns observed in Field Test #1-#2.
