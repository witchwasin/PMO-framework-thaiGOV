<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# WWS Framework — ThaiGov Edition

> **Witchwasin's PMO Framework for Thai Government IT Projects**
> Personal PMO methodology codified for IT projects with Thai government agencies, state enterprises, and public organizations.

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE-OPEN.md)
[![License: Commercial](https://img.shields.io/badge/Commercial-Available-green.svg)](LICENSE-COMMERCIAL.md)
[![Version](https://img.shields.io/badge/Version-1.4.5-orange.svg)](VERSION)

---

## 🎯 What is this?

WWS Framework — **ThaiGov Edition** is a project management framework specifically designed for IT projects running with Thai government agencies. It addresses the unique context that international frameworks (PMBOK 7, PRINCE2, Agile) don't fully cover:

- 🇹🇭 **Thai gov regulatory grounding** — พ.ร.บ.จัดซื้อจัดจ้าง 2560, PDPA, ITA, e-GP, สตง.
- 🇹🇭 **Committee De-risking** — Acceptance committee fear/liability framework (ม.121 protection)
- 🇹🇭 **TOR ambiguity detection** — Thai-specific keyword patterns (เทียบเท่า, ไม่น้อยกว่า, ตามที่กำหนด)
- 🇹🇭 **Bid-Response 3-layer pattern** — Thai e-bidding-specific
- 🤖 **AI augmentation** — 14 prompts + JSON schemas + eval harness across all phases
- 🏗 **SA Structural Track** — 4 SA-owned sub-tasks + ADR + System Design templates (v1.4.0)

## ⚡ Quick Start

```bash
# Clone the framework
git clone https://github.com/witchwasin/wws-framework-thaiGOV.git
cd wws-framework-thaiGOV

# Read the entry guide (25-30 min)
open GUIDEBOOK.md

# OR start the interactive course in Claude Code (3-3.5 hr)
# (requires Claude Code CLI: https://claude.com/claude-code)
claude
> /start-onboarding
```

## 📚 Discovery Paths

Three ways to learn this framework — pick what fits your style:

### 1. Interactive Course (~3-3.5 hr · hands-on)

```
/start-onboarding
```

7 lessons (Setup Gate → Prelude → Phase 1-5 walkthroughs) with synthetic SLIS engagement case study. Storytelling pedagogy. Requires [Claude Code CLI](https://claude.com/claude-code).

Details: [`Onboarding-Course/README.md`](Onboarding-Course/README.md)

### 2. Architectural Reading (~25-30 min)

[`GUIDEBOOK.md`](GUIDEBOOK.md) — narrative on Why + Problems + Solutions + Guidelines. 5-Phase executive summary, 10 Signature Methods, Mode Matrix, AI augmentation strategy.

### 3. Operational Step-by-Step (~30-40 min)

[`ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md`](ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md) — chronological 14 stages from Pre-Award through retention release (month 30). Every stage with input/action/output/sign-off + Thai-specific regulations.

## 🏗 Framework Architecture

```
5 Phases × 13 Components × 117+ sub-tasks
│
├── Phase 1 · Pre-Project & TOR Decoding (25 sub-tasks)
│   └── Decode TOR → RTM → Compliance → Boundary Matrix
├── Phase 2 · Master Planning (24 sub-tasks)
│   └── WBS → CPM → FSD/SOW → System Design + ADR → Resource Plan
├── Phase 3 · Execution & Unblocking (24 sub-tasks)
│   └── Parallel Dev → Walkthrough → Hardware Audit
├── Phase 4 · UAT & Go-Live (24 sub-tasks)
│   └── Migration → PenTest → UAT → Committee Acceptance ⭐
└── Phase 5 · Closure & Hypercare (18 sub-tasks)
    └── Hypercare Gap → Lessons KB → Retention Release
```

### 10 Signature Methods

1. **Visitor Pattern** (meta) — Persona rotation per phase
2. **Walkthrough Approval** — Formal time-boxed sign-off ceremony
3. **Time Box** — Force-decision via fixed duration, variable scope
4. **Black Box Initiative** — Anti-bottleneck sync-only sessions
5. **Stealth Discovery** — Quiet 1-on-1 to surface silent veto
6. **Undercover Audit** — Verify ground truth without alerting target
7. **50 Reports** — Triangulate via 50 small data points
8. **Hypercare Gap Analysis** — 5-dim coverage check
9. **Committee De-risking** ⭐ — Wrap acceptance in regulatory armor (Thai-gov-specific)
10. **Tech Lead Interface** — Structured PM↔SA/TL handoff (4 boundaries)

Details: [`ThaiGov-Sector/_methods/README.md`](ThaiGov-Sector/_methods/README.md)

## 🤖 AI Augmentation

This framework ships with production-grade AI assistance:

- **14 AI prompts** (Apache 2.0 portions: 9 open · 5 commercial)
- **14 JSON Schemas** (Draft 2020-12) for output validation
- **Eval harness** with 3 LLM providers (Anthropic, OpenAI, Ollama)
- **27 evaluation fixtures** with expected outputs

Details: [`ThaiGov-Sector/_shared/prompts/`](ThaiGov-Sector/_shared/prompts/) + [`_shared/eval/`](ThaiGov-Sector/_shared/eval/)

## 📜 License Model — Dual-License (Open Core)

This framework uses an **Open Core** licensing model:

### ✅ Open Core (Apache 2.0) — Free, Adapt Freely

- All methodology documentation
- 10 signature methods
- Phase 1 sub-tasks (including 1.1.5.5 SA Tech Assumption)
- Checklists, diagrams, references
- Quick Reference, Rosetta Stone (PMBOK/PRINCE2 crosswalks)
- Onboarding Course (lesson content)
- See: [`LICENSE-OPEN.md`](LICENSE-OPEN.md)

### ⚠️ Commercial — Requires Written Agreement

- AI prompts (`_shared/prompts/`)
- Templates (Business-Case, Risk-Register, DPIA, etc.)
- Eval harness
- Phase 2-5 detailed sub-task procedures
- Personal study/citation = **Permitted Free Use Tier** (LICENSE-COMMERCIAL § 2)
- See: [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md)

> **TL;DR:** Read the framework, learn the methodology, cite freely. Run it commercially as a packaged offering → need a license.

License router: [`LICENSE.md`](LICENSE.md)

## 🧭 When to Use This Framework

✅ **Use it when:**

- Running IT projects with Thai government agencies, state enterprises, or public organizations
- Need to navigate กรรมการตรวจรับ acceptance dynamics
- Working under พ.ร.บ.จัดซื้อจัดจ้าง 2560
- Multi-phase IT delivery with formal sign-offs at each gate

⚠️ **Not the right fit for:**

- Private SaaS / B2B without committee + procurement act → Use Scrum + PMBOK 7
- Internal corporate IT (no external bid) → Use Agile + RACI
- Pure infrastructure ops (no project) → Use ITIL / SRE
- Multi-national without Thai law context → Use PMBOK 7 + local-counsel

## 🌍 Cross-Reference to International Standards

This framework deliberately maps to international standards so it can be defended in audits or paired with PMBOK/PRINCE2-trained teams:

| WWS Phase | PMBOK 7 Performance Domain | PRINCE2 Stage |
|---|---|---|
| Phase 1 — Pre-Project & TOR | Stakeholders + Planning + Uncertainty | SU + IP |
| Phase 2 — Master Planning | Planning + Team | IP (Plan portion) |
| Phase 3 — Execution & Unblocking | Delivery + Team + Measurement | CS + MP |
| Phase 4 — UAT & Go-Live | Delivery + Measurement | CS + SB |
| Phase 5 — Closure & Hypercare | Project Work + Stakeholders | CP |

Full crosswalk: [`ThaiGov-Sector/Rosetta-Stone.md`](ThaiGov-Sector/Rosetta-Stone.md)
ISO 21502:2020 map: [`ThaiGov-Sector/_shared/crosswalk/`](ThaiGov-Sector/_shared/crosswalk/)

## 🤝 Contributing

This framework is owned and maintained by Witchwasin (witchwasin@gmail.com). Contributions are welcome under the Open Core scope:

- [`CONTRIBUTING.md`](ThaiGov-Sector/CONTRIBUTING.md) — How to contribute (DCO sign-off, PR template)
- [`GOVERNANCE.md`](ThaiGov-Sector/GOVERNANCE.md) — BDFL, decision tiers, succession plan
- [`CLA.md`](ThaiGov-Sector/CLA.md) — Contributor License Agreement (DCO + Individual + Corporate)
- [`CODE_OF_CONDUCT.md`](ThaiGov-Sector/CODE_OF_CONDUCT.md) — Contributor Covenant 2.1

## 📞 Contact

- **Commercial inquiries:** witchwasin@gmail.com (subject: "WWS Commercial License Inquiry")
- **Bug reports / feedback:** GitHub Issues
- **General questions:** witchwasin@gmail.com

## 🗺 Where to Find Things

| Need | Open |
|---|---|
| Big picture | [`GUIDEBOOK.md`](GUIDEBOOK.md) |
| Step-by-step operational guide | [`ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md`](ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md) |
| Reading plan | [`READING-ORDER.md`](READING-ORDER.md) |
| Bootstrap new engagement | [`HOW-TO-CLONE.md`](HOW-TO-CLONE.md) |
| Interactive course | [`Onboarding-Course/README.md`](Onboarding-Course/README.md) |
| Phase deep-dive | [`ThaiGov-Sector/Phase-1-*`](ThaiGov-Sector/) through `Phase-5-*` |
| 10 methods | [`ThaiGov-Sector/_methods/`](ThaiGov-Sector/_methods/) |
| AI prompts (commercial) | [`ThaiGov-Sector/_shared/prompts/`](ThaiGov-Sector/_shared/prompts/) |
| First-day for new team member | [`ThaiGov-Sector/ONBOARDING.md`](ThaiGov-Sector/ONBOARDING.md) |
| Glossary (Thai gov terms) | [`ThaiGov-Sector/GLOSSARY.md`](ThaiGov-Sector/GLOSSARY.md) |
| Version history | [`ThaiGov-Sector/CHANGELOG.md`](ThaiGov-Sector/CHANGELOG.md) |

---

## 📌 Version

Current: `1.4.5` ([VERSION](VERSION) is single source of truth)

See [`ThaiGov-Sector/CHANGELOG.md`](ThaiGov-Sector/CHANGELOG.md) for full history.

---

*Built and maintained by Witchwasin · For Thai PMs and teams running IT projects with the public sector*
