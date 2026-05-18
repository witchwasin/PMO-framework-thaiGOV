# 2.3 Data-Driven Resource Plan

> **Mission:** Right people, right time, right skill — backed by data not guessing

---

## 🎯 What & When

- **Trigger:** WBS + FSD have stable scope
- **Owner:** PM + Resource Manager
- **Effort:** 3-7 วัน

## 📥 Inputs

- WBS (2.1)
- FSD (2.2)
- Team skill matrix
- Availability calendar (vacation, parallel projects)
- Historical productivity data (จาก past projects)

## 📤 Outputs

- `resource-plan.xlsx` — assignment matrix
- `skill-gap-analysis.md`
- `hiring-training-plan.md` (ถ้ามี gap)
- `vendor-coordination-plan.md` (ถ้ามี sub-contract)

## 🧬 Method Used

- 50 Reports Method — data-driven sizing (analogous from historical project)

## 🤖 AI Augmentation

- Effort estimator (จาก spec + historical data)
- Skill matcher (req → who can do)
- Conflict detector (over-allocation)

## ✅ Sub-tasks (detailed)

1. **2.3.1 Skill Inventory** — ทีม + skill matrix
2. **2.3.1 Effort Estimation** — per WBS task (data-driven)
3. **2.3.3 Assignment** — task → person (with backup)
4. **2.3.4 Capacity Balancing** — แต่ละสัปดาห์ ใครทำอะไร %
5. **2.3.5 Skill Gap Plan** — gap → hire / train / outsource decision
6. **2.3.6 Vendor Coordination** — sub-contract scope + governance
7. **2.3.7 Onboarding Plan** — new joiner schedule
8. **2.3.8 Continuity Plan** — backup สำหรับ key role

## 🎯 Exit Criteria

- 100% WBS task มี owner
- Capacity ≤ 100% ทุกสัปดาห์
- Skill gap addressed (มี plan)
- Sign-off PM + Tech Lead

## ⚠️ Anti-patterns

- ❌ Single-point-of-failure ใน key role
- ❌ Over-allocation > 100% — burnout risk
- ❌ Vendor scope blur — ไม่ชัดว่าใครทำอะไร

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
