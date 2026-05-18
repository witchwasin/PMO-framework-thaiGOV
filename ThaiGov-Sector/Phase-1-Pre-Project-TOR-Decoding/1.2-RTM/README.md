# 1.2 Requirement Traceability Matrix (RTM)

> **Mission:** ทุก requirement → trace ได้จาก TOR → deliverable → test → sign-off

---

## 🎯 What & When

- **Trigger:** 1.1 TOR Ingestion complete (มี structured requirement list)
- **Owner:** PM + Tech Lead
- **Effort:** 3-7 วัน
- **Living document:** update ตลอด project (ไม่ใช่ one-shot)

## 📥 Inputs

- Output ของ 1.1 (tor-extracted.yaml + sections.md)
- Existing system inventory (ถ้ามี)

## 📤 Outputs

- `rtm.xlsx` — main RTM (1 row per requirement)
- `rtm-coverage-report.md` — gap + duplication analysis
- `requirement-conflicts.md` — official vs. real-need conflicts

## 🧬 Method Used

- Stealth Discovery — uncover real needs vs. stated
- 50 Reports Method — data-driven validation

## 🤖 AI Augmentation

- RTM auto-generator (จาก TOR + clarification)
- Coverage analyzer (ระบุ requirement orphan / duplicate)
- Test case mapper (req → test scenario draft)

## ✅ Sub-tasks (detailed)

1. **1.2.1 Requirement Inventory** — รวบรวม req จาก TOR + clarification + Stealth Discovery
2. **1.2.2 Requirement Normalization** — standardize format (FR/NFR, must/should/could, atomicity)
3. **1.2.3 Mapping to Deliverable** — แต่ละ req → which deliverable / module
4. **1.2.4 Mapping to Test/Acceptance** — แต่ละ req → how to verify
5. **1.2.5 Owner Assignment** — แต่ละ req → who responsible
6. **1.2.6 Priority/MoSCoW** — Must / Should / Could / Won't
7. **1.2.7 Conflict Resolution** — official vs. real need (จาก Stealth) → escalation plan
8. **1.2.8 Baseline Sign-off** — RTM v1.0 frozen → change control เข้า Phase 2

## 🎯 Exit Criteria

- ทุก requirement มี: ID + description + source + priority + owner + acceptance criteria
- 100% coverage — no orphan, no duplicate (or explicit exception)
- Conflicts resolved or escalated
- RTM baseline signed off by Lead PM + Tech Lead

## ⚠️ Anti-patterns

- ❌ RTM ไม่ update — เป็น dead doc ตั้งแต่ Week 2
- ❌ ทำ RTM แต่ไม่ใช้ใน change request — ไม่ trace impact
- ❌ Atomic ไม่พอ — 1 row = หลาย req → trace ลำบาก

## 🚧 Status

v0.2.0 — Sub-tasks detailed (see `X.Y.Z-*.md` files in this folder)
