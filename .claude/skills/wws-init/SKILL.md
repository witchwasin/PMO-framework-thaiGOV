---
name: wws-init
description: Bootstrap engagement ใหม่จาก WWS Framework — clone framework skeleton, sanitize, setup engagement folder, generate kickoff checklist. Trigger keywords - "wws init", "new engagement", "new gov project", "เริ่มโปรเจครัฐ", "clone WWS", "setup TOR project"
origin: WWS Framework
version: 0.2.0
triggers:
  - "wws init"
  - "new engagement"
  - "new gov project"
  - "เริ่มโปรเจครัฐ"
  - "clone WWS"
  - "setup TOR project"
  - "bootstrap engagement"
related_skills:
  - wws-stakeholder-discovery
  - wws-tor-decode
  - wws-findings
  - wws-decision-log
  - wws-method-pick
---

# WWS Init Skill

> **Domain:** Engagement bootstrap จาก WWS Framework (ThaiGov-Sector หรือ ThaiGeneral-Sector)
> **Trigger:** เมื่อได้ TOR / RFP / งานใหม่ → ต้อง setup workspace
> **Source of Truth:** `02-WWSFramework/{ThaiGov-Sector,ThaiGeneral-Sector}/`

---

## 🎯 When to use

- ได้ TOR ใหม่ — ก่อนเริ่ม Phase 1.1
- รับงาน gov / private new engagement
- ต้อง clone framework + sanitize ก่อน share ทีม
- Re-initialize ตัวอย่าง (test bed) สำหรับ training

## 📋 Pre-flight Checklist (Step 0)

ก่อน init ต้อง confirm:
- [ ] Edition? `ThaiGov-Sector` หรือ `ThaiGeneral-Sector` (ดู `Rosetta-Stone.md` ถ้าไม่แน่ใจ)
- [ ] Engagement archetype? (bid-response / vendor-selected / historical-audit / live-execution)
- [ ] Intake mode? (live / historical) — กระทบ Phase 1 exit criteria
- [ ] Target folder? (แนะนำ `02-WWSFramework/My_project/<YYYY-engagement-slug>/`)
- [ ] Privacy tier? (per `feedback_test-data-strict-privacy` — TOR artifact = NEVER share)

## 🔧 How it works (Workflow)

### Step 1 — Determine edition (3 นาที)

```
Ask user:
  Q: หน่วยงานปลายทาง = รัฐ / รัฐวิสาหกิจ / เอกชน ?
  → รัฐ / รัฐวิสาหกิจ → ThaiGov-Sector
  → เอกชน → ThaiGeneral-Sector

  Q: TOR ลักษณะ = bidding / negotiated / historical doc ?
  → bidding → archetype "bid-response"
  → negotiated → archetype "vendor-selected"
  → historical → archetype "historical-audit"
```

### Step 2 — Scaffold engagement folder (5 นาที)

```bash
SRC=02-WWSFramework/ThaiGov-Sector/   # หรือ ThaiGeneral-Sector
DST=02-WWSFramework/My_project/<YYYY-slug>/

# Copy framework structure (read-only reference)
# DO NOT copy — symlink หรือ reference เพื่อ updates ไหลตรง
ln -s "$PWD/$SRC" "$DST/_framework"

# Create engagement-specific dirs
mkdir -p "$DST"/{_input,Phase-1-outputs,Phase-2-outputs,Phase-3-outputs,Phase-4-outputs,Phase-5-outputs,logs}
touch "$DST"/_findings.md
```

### Step 3 — Generate engagement metadata (2 นาที)

สร้าง `<DST>/engagement.yaml`:

```yaml
engagement:
  id: <YYYY-slug>
  edition: ThaiGov-Sector  # หรือ ThaiGeneral-Sector
  archetype: bid-response | vendor-selected | historical-audit | live-execution
  intake_mode: live | historical
  framework_version: <copy จาก _framework/CHANGELOG.md head>
  started: <YYYY-MM-DD>
  privacy_tier: strict  # default
  customer_anonymized_id: ENG-2026-A  # NEVER ใส่ชื่อจริง
```

### Step 4 — Kickoff checklist (3 นาที)

Output: 1-page kickoff plan with:
- [ ] Phase 1.1.1 RAW Intake — เริ่ม
- [ ] Method choice — แนะนำ Stealth Discovery ถ้า bid-response
- [ ] Eval harness config — `cp _shared/eval/config.yaml.example config.yaml`
- [ ] Phase 1 exit criteria — show จาก `_shared/checklists/phase-1-exit.md`

### Step 5 — Privacy gate (mandatory)

Run `.claude/hooks/scope-check.sh` หรือ manual:
- [ ] ไม่มี customer name ใน `engagement.yaml`
- [ ] ไม่มี file outside `_input/` ที่มี TOR text
- [ ] `.gitignore` มี `_input/` แล้ว

## ⚠️ Anti-patterns

- ❌ Copy framework files ทั้งหมดเข้า engagement folder → divergence · maintain ไม่ไหว
- ❌ ใช้ engagement slug = ชื่อจริงลูกค้า → leak ใน git log
- ❌ Skip privacy gate → CB-16 violation
- ❌ Mix edition (Gov + Private) ใน engagement เดียว

## ✅ Exit Criteria

- ✅ `engagement.yaml` created
- ✅ Folder structure scaffolded
- ✅ Privacy gate passed
- ✅ Kickoff checklist printed
- ✅ Ready for `wws-tor-decode`

## 🔗 Cross-References

- Next skill: [`wws-tor-decode`](../wws-tor-decode/SKILL.md)
- Framework: [`02-WWSFramework/ThaiGov-Sector/README.md`](../../../02-WWSFramework/ThaiGov-Sector/README.md)
- Privacy: `feedback_test-data-strict-privacy.md` memory
- Methods: [`wws-method-pick`](../wws-method-pick/SKILL.md)
