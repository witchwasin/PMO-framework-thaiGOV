# Lesson 3 · Phase 3 Execution & Unblocking — Q&A

> Directory `Lesson-3-Methods-Selection/` · content = Phase 3 (per v1.2.0)

---

## Q: Sprint 0 vs Sprint 1 · ต่างกันยังไง?

**A:**
- **Sprint 0** = setup phase · env · cred · pipeline · backlog refine · NOT building product
- **Sprint 1** = first real build sprint · Definition of Done applies

**3.1.1.5 Detailed Design Review** = gate ระหว่าง Sprint 0 → Sprint 1
- ตรวจ env ready · cred in vault · sandbox access OK
- ตรวจ design package ครบ (5 sub-sections)
- Verdict GO/CONDITIONAL_GO/NO_GO

**Why gate matters:** Sprint 1 stall = team idle · contractual time wasted · expensive

---

## Q: Phase 3 = 11 months for SLIS · จะ navigate ยังไง?

**A:** Break into checkpoints (per `_shared/checklists/phase-3-exit.md`):

**Monthly cadence:**
- Each month: 1-2 sprint cycles · velocity review · defect closure check
- Month 3 (Sprint 5-6): catalog + patron module milestone (M2)
- Month 7 (Sprint 9-10): circulation + cross-library (M3)
- Month 10-11 (Sprint 11-14): analytics + open API + stabilization

**Major events:**
- 3.1.7 Mid-Build Review (Month 5-6) = customer formal checkpoint
- 3.1.8 Build Stabilization (Month 10-11) = code freeze
- 3.2 Walkthrough Approval (per milestone) = sign-off

→ ไม่ใช่ 11 month "marathon" · เป็น 6-7 milestone "sprints"

---

## Q: Defect Severity × Priority · จัดยังไง?

**A:** Standard rubric:

**Severity** (technical impact):
- S1 Critical — system down · data loss
- S2 Major — feature broken · workaround painful
- S3 Minor — cosmetic · workaround easy
- S4 Trivial — typo · enhancement request

**Priority** (business urgency):
- P1 Urgent — must fix this sprint
- P2 High — fix next sprint
- P3 Medium — fix when possible
- P4 Low — backlog · maybe never

**Combined matrix:**
- S1×P1 = drop everything · hotfix
- S2×P1 = current sprint
- S3×P3 = next sprint or two
- S4×P4 = backlog · close if not done in 3 sprints

**Phase 4 entry gate:** No S1/S2 open · S3 ≤ 5 · S4 unlimited (cosmetic)

---

## Q: Walkthrough Approval = formal · เสียเวลาไหม?

**A:** 90 min · time-boxed · ไม่ใช่ "long meeting"

**Why formal beats informal:**
- Customer feedback ที่ scattered → consolidated decision
- Sign-off form = audit trail
- Time-box = ไม่ drift
- "Black-box framing" = customer ไม่ต้อง understand technical detail · just accept/reject/note

**Frequency:**
- Per major deliverable (typical 4-6 walkthroughs in Phase 3)
- Mid-Build Review (3.1.7) = 1 of these · with bigger scope

**Anti-pattern:** Skip walkthrough → customer "surprise" at Phase 4 · expensive rework

---

## Q: Hardware Site Audit (3.3) · จำเป็นไหม?

**A:** ✅ Mandatory if HW component in BoQ · skip otherwise

**SLIS = software-mostly** (cloud-based) · 3.3 might be:
- Minimal: verify 220 branches มี hardware ที่ run system (existing infra check · BoQ ไม่มี new HW)
- Skipped: ถ้า contract spec "BYO infrastructure"

**For other engagements:**
- Server procurement · DC build = full audit
- Edge device deployment · sensor installation = on-site sample
- Network equipment = supply chain verification

→ Use Undercover Audit method · cover story · sample inspect

---

## Q: 3.1.1.5 SA+TL Joint Gate · ใครเป็น decision-maker?

**A:** **SA + TL = joint decision** · PM = facilitator (no decision authority on tech)

**SA's lens:**
- Design correctness (system-level architecture)
- Coverage matrix (RTM · tech-assumptions · NFRs · integrations)
- Cross-component consistency

**TL's lens:**
- Implementation feasibility (code-level)
- Team capacity to build per design
- Test strategy practicality

**PM's role:**
- Schedule meeting · facilitate Q&A
- Capture verdict in sign-off form
- Track open items in RAID
- File Tech Lead Interface Boundary #4 form

→ Joint review = checks-and-balances · ไม่ใช่ single decision-maker

---

## Q: ถ้า engagement = `historical+audit` mode · Phase 3 ทำยังไง?

**A:** Phase 3 = audit existing build · ไม่ build ใหม่

**Live + Bid (default · SLIS):** Phase 3 full · 11 mo
**Historical + Audit:** Phase 3 truncated · ~2-3 weeks audit:
- Walk existing code base (audit code review process)
- Verify integration matrix vs spec
- Sample defect register history
- Audit walkthrough MOMs vs deliverable
- Output: audit report + gap log

**Cannot do:**
- New sprint planning
- Active defect triage
- Build stabilization (project ended)

→ Mode declaration กำหนด scope · check Lesson 0.5 Prelude § Mode Matrix

---

## Q: Tech Lead Interface Boundary #4 · เน้นอะไร?

**A:** Boundary #4 = end of Phase 3.1 Sprint 0 · "Dev Readiness Handoff"

**Standard 5 Q:**
1. Dev env · staging env · access · credentials เซ็ตเสร็จแล้ว?
2. CI/CD min stages running (build + unit test)?
3. Sprint 1 backlog refined · estimated · committed?
4. Definition of Done agreed · documented?
5. Sprint cadence + ceremony schedule locked?

**Participants:** PM + Tech Lead + (Sprint Master) · 45 min

**Sign-off form:** `handoffs/boundary-4-YYYY-MM-DD.md`

→ Sprint 1 starts ON TIME = unlock value · stall = expensive

---

## ยังติด?

```
/start-onboarding stuck <ปัญหา>
```

หรือ email: `witchwasin@gmail.com` (subject: "Lesson 3 Phase 3 stuck")
