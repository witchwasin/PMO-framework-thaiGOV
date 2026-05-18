# 4.3 UAT Script Mapped to RTM

> **Mission:** Customer-driven test ที่ครอบทุก requirement (RTM coverage 100%)

---

## 🎯 What & When

- **Trigger:** Internal test complete + system stable
- **Owner:** PM + Business Owner + Test Lead
- **Effort:** 2-6 สัปดาห์ (script + execution + defect cycle)

## 📥 Inputs

- RTM v1.x (จาก Phase 1.2, updated)
- FSD (Phase 2.2)
- Business flow + scenarios
- Tester pool (business users)
- Environment + test data

## 📤 Outputs

- `uat-plan.docx`
- `uat-scripts.xlsx` — per RTM requirement
- `uat-defect-log.xlsx`
- `uat-execution-log.md`
- `uat-signoff.pdf`

## 🧬 Method Used

- Walkthrough Approval (UAT sign-off variant)

## 🤖 AI Augmentation

- UAT script generator (จาก RTM + FSD)
- Test data synthesizer (PII-safe)
- Defect classifier (Severity × Priority)

## ✅ Sub-tasks (detailed)

1. **4.3.1 UAT Plan** — scope, schedule, tester, environment
2. **4.3.1 Script Generation** — per requirement (RTM-mapped)
3. **4.3.3 Test Data Prep** — PII-safe + edge cases
4. **4.3.4 Tester Onboarding** — business user training
5. **4.3.5 Test Execution** — track per scenario
6. **4.3.6 Defect Cycle** — log → triage → fix → retest
7. **4.3.7 UAT Walkthrough** — force decision on defer/fix borderline cases
8. **4.3.8 Sign-off** — business owner formal acceptance

## 🎯 Exit Criteria

- 100% RTM coverage tested
- All Critical/High defects fixed
- Medium/Low defects accepted or deferred (with sign-off)
- Business Owner signed off

## ⚠️ Anti-patterns

- ❌ UAT script ไม่ map RTM — gap in coverage
- ❌ Use tech team as testers — not real UAT
- ❌ Production data ใน UAT — PDPA violation
- ❌ Long defect cycle ไม่ resolve — UAT drag indefinitely

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
