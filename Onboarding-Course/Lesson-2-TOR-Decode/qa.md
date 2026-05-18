# Lesson 2 · Phase 2 Master Planning — Q&A

> Directory `Lesson-2-TOR-Decode/` · content = Phase 2 (per v1.2.0)

---

## Q: 2.1.7.5 vs 2.2.8.5 · ต่างกันยังไง?

**A:** Both SA-owned · ต่าง scope:

| Sub-task | Scope | Output | When |
|---|---|---|---|
| **2.1.7.5 WBS Tech Review** | Review WBS coverage (gate · approve/reject) | Sign-off + gaps YAML | Before 2.1.8 Baseline Sign-off |
| **2.2.8.5 System Design + ADR** | Synthesize FSD → architecture artifacts (create · not just review) | system-design.md + ADR set + diagrams | After 2.2.8 Review Cycle · before Phase 2 exit |

**2.1.7.5 = gate** (verify WBS · 8-cat checklist) · 0.5-1 day
**2.2.8.5 = create** (design + ADRs · 3-7 day)

→ Pair · ทั้งคู่ SA-owned · ทั้งคู่ feed Tech Lead Interface boundaries (#2 + #3)

---

## Q: ADR ต้องเขียนกี่ records?

**A:** Typical:
- Small engagement: 8-12 ADRs
- Medium engagement (SLIS): 15-25 ADRs
- Large engagement: 25-50 ADRs

**Decision categories ที่ต้อง ADR:**
- Stack (DB · framework · runtime · OS)
- Pattern (monolith vs microservices · sync vs async · REST vs gRPC)
- Integration (per partner · auth · failure mode)
- Data (schema · migration · partition · backup)
- Security (auth · authz · encryption · audit)
- Deployment (on-prem · cloud · K8s · VM · CI/CD)
- Cross-cutting (logging · monitoring · feature flag · i18n)

→ ใช้ template `_shared/templates/adr-template.md.tmpl` · keep title imperative + short

---

## Q: WBS Infrastructure Checklist 49 Q · ใช้กี่ ชม.?

**A:** 60-90 min walk-through (formal · per `wbs-infrastructure-checklist.md`)

**Schedule:**
- Prep (24 hr before): SA + TL each read tech-assumptions.yaml + WBS baseline
- Meeting (60-90 min): PM facilitate · SA + TL contribute · walk 8 categories
- Solo review (30-60 min): SA tally · verdict · sign-off

**Tip:** ถ้า engagement small (10 day to 1 month) · ใช้ subset (~20 Q · skip non-applicable) · ไม่จำเป็นต้อง 49 ครบ

---

## Q: Phase 2 timeline 4-6 weeks · ทำทันไหม?

**A:** ทันถ้า run parallel + leverage Phase 1 outputs:

**Sample 5-week calendar:**
- Week 1 (Day 14-18): 2.1 CPM core (WBS · activity · dependency · duration)
- Week 2 (Day 19-23): 2.1 CPM tail (resource · CPM analysis · milestone) + start 2.2 (FSD outline)
- Week 3 (Day 24-28): 2.1.7.5 WBS Tech Review + 2.1.8 Sign-off + 2.2 FSD body
- Week 4 (Day 29-32): 2.2.7 Acceptance Criteria + 2.2.8 Review Cycle + 2.3 Resource Plan
- Week 5 (Day 33-37): **2.2.8.5 System Design + ADR** (3-7 day · biggest single sub-task) + Phase 2 exit

**Bottleneck:** 2.2.8.5 SA-owned (~3-7 day) · ถ้า SA part-time = longer · plan ahead

---

## Q: PM ไม่ใช่ tech native · 2.1.7.5 + 2.2.8.5 จะ navigate ยังไง?

**A:** **คุณไม่ต้อง do tech work · PM facilitate · SA leads**

**Your role in 2.1.7.5:**
- จัดเวลา 60-90 min meeting · PM + SA + TL
- Walk WBS infra checklist · ask Q · capture verdict
- Track open items in RAID register
- Make sure SA + TL sign-off ก่อน 2.1.8

**Your role in 2.2.8.5:**
- Coordinate · SA write system-design.md + ADRs
- Review for stakeholder readability (= "PM อ่านเข้าใจไหม"?)
- Schedule Tech Lead Interface Boundary #3 sign-off meeting
- Make sure boundary form filed · Phase 2 exit gate cleared

**ใช้ Tech Lead Interface method 10 (v1.3.2):**
- Boundary #2 (end Phase 2.1) = WBS Tech Review handoff
- Boundary #3 (end Phase 2.2) = FSD + ADR handoff
- Standard Q list ให้ PM ไม่ต้อง improvise · ตามแบบ

→ PM = facilitator · ไม่ใช่ decision-maker on tech

---

## Q: System Design package ใหญ่มาก · จำเป็นต้องครบทุกส่วนไหม?

**A:** ครบ · แต่ depth ปรับได้:

| Component | Minimum (small engagement) | Full (medium SLIS) | Why |
|---|---|---|---|
| Component diagram | 1 high-level | 1 detailed (~12-15 components) | Boxes + interactions + auth · ห้าม marketing slide |
| Sequence diagrams | 3 (login · key action · error) | 5-8 (incl. integration + async) | Error paths = where defects live · must have |
| Deployment diagram | 1 (primary + envs) | 1 (primary + DR + zones) | Network zones + tier separation |
| ADR set | 8-12 | 15-25 | ทุก architectural decision = 1 ADR |
| Coverage matrix | RTM only | RTM + tech-assumptions + integrations + NFRs | 100% traceability |

**Skip-able:** detailed C4 levels 3-4 (class diagram) ถ้า team practice already established

---

## Q: "Tech Lead Interface" Boundary #2 + #3 · เป็น meeting แยกหรือรวมกัน?

**A:** **แยก** · ตามลำดับ phase boundary

**Boundary #2 (end of Phase 2.1):**
- ก่อน 2.1.8 Baseline Sign-off
- PM + SA + TL · 90 min
- Q list: WBS Tech Review (5 Q standard)
- Sign-off form: `handoffs/boundary-2-YYYY-MM-DD.md`

**Boundary #3 (end of Phase 2.2):**
- ก่อน Phase 2 exit
- PM + SA + TL + Vendor lead · 60-90 min
- Q list: FSD + ADR Handoff (4 Q standard)
- Sign-off form: `handoffs/boundary-3-YYYY-MM-DD.md`

**Why separate:** Each = different scope decision · separate sign-off chain · separate audit trail

→ ใช้ `_methods/Tech-Lead-Interface.md` standard Q lists

---

## Q: ถ้า engagement = `historical+audit` mode · Phase 2 ทำยังไง?

**A:** Phase 2 **truncated** · audit-only mode

**Live + Bid (default · SLIS):** Phase 2 ทุก sub-task เต็ม

**Historical + Audit:**
- 2.1 CPM = audit existing schedule (ไม่สร้างใหม่)
- 2.2 FSD = audit existing spec (verify completeness)
- 2.1.7.5 + 2.2.8.5 SA Track = audit existing decisions (verify ADR exist · coverage matrix complete)
- 2.3 Resource Plan = N/A (project ended)

**Output:** Audit report · gap log · no new baseline

→ Mode declaration กำหนด Phase 2 scope · check Lesson 0.5 Prelude § Mode Matrix

---

## ยังติด?

```
/start-onboarding stuck <ปัญหา>
```

หรือ email: `witchwasin@gmail.com` (subject: "Lesson 2 Phase 2 stuck")
