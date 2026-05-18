---
description: WWS Framework command router — wws init / wws tor / wws findings / wws phase-exit / wws method / wws rosetta / wws compliance-check
---

# /wws — WWS Framework Command Router

Use this command to access WWS Framework skills with short syntax.

## Subcommands

| Syntax | Routes to skill | Purpose |
|---|---|---|
| `/wws init` | `wws-init` | Bootstrap engagement ใหม่ |
| `/wws tor` | `wws-tor-decode` | Phase 1.1 TOR Ingestion (guided) |
| `/wws stakeholder-discovery` | `wws-stakeholder-discovery` | Pre-TOR Socratic interview |
| `/wws findings` | `wws-findings` | Capture F-/L-/I- |
| `/wws decision-log` | `wws-decision-log` | ADR-NNNN per engagement |
| `/wws phase-exit` | `wws-phase-exit` | Phase exit gate runner |
| `/wws method` | `wws-method-pick` | Method recommender (9 methods) |
| `/wws rosetta` | `wws-rosetta` | PMBOK / PRINCE2 lookup |
| `/wws compliance-check` 🆕 v1.1.0 | `wws-compliance-check` | Thai gov legal-risk keyword scanner |
| `/wws onboard` 🎓 v1.2.3 | `wws-course-runner` | Launch Onboarding Course (6 lessons 0-5 · ~2-2.5 hr · Lesson 0 Setup Gate) — alias of `/start-onboarding` |
| `/wws pre-handoff-review` | `wws-pre-handoff-review` | Adversarial review ก่อน phase-exit |
| `/wws fix` | `wws-fix` | Auto-apply doctor's Tier 1/2 fixes |
| `/wws doctor` | (agent) `wws-doctor` | Run health check + report |
| `/wws status` | (inline) | แสดง engagement state ปัจจุบัน |

## Args (optional)

- `/wws tor 1.1.3` — เริ่ม sub-task 1.1.3 โดยตรง
- `/wws findings F` — capture Friction
- `/wws findings L` — capture Learning
- `/wws findings I` — capture Improvement
- `/wws phase-exit 1` — exit gate ของ Phase 1
- `/wws method Stealth` — เปิด Stealth Discovery method
- `/wws method Committee` — เปิด Committee De-risking method (Phase 4 acceptance)
- `/wws compliance-check <file>` — scan file for legal-risk keywords
- `/wws compliance-check <file> --severity=high` — show high-risk only

## Default

ถ้าไม่ใส่ subcommand → list available + ask
