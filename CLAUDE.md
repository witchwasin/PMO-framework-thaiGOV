<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# CLAUDE.md — WWS Framework ThaiGov Edition

> **AI Entry Point** — for AI agents (Claude Code, Cursor, Codex, Gemini) when opening this repository
> **Audience:** PM, SA, Tech Lead, or BA using this framework on a real engagement
> **Version:** 1.4.5

---

## 🎯 What This Repo Is

This is the **WWS Framework — ThaiGov Edition**, a project management framework for IT projects with Thai government agencies. It is NOT a personal workspace. The framework is published as a standalone open-source project under a dual-license model:

- **Open Core** (Apache 2.0) — methodology, methods, checklists, references
- **Commercial** — AI prompts, templates, eval harness, Phase 2-5 detailed procedures

When users interact with this repo, they expect AI agents to:

1. Help them learn the framework (point to GUIDEBOOK, Onboarding Course, READING-ORDER)
2. Help them run the framework on a real engagement (use `/wws` skills, follow phase sub-tasks)
3. Honor license boundaries (don't help productize commercial portions without acknowledging the license)

## 🚀 Quick Routing for AI Agents

| User intent | Direct them to |
|---|---|
| "I'm new to the framework" | [`GUIDEBOOK.md`](GUIDEBOOK.md) or `/start-onboarding` (interactive course) |
| "Where do I start operationally?" | [`ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md`](ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md) |
| "I'm starting a new engagement" | [`HOW-TO-CLONE.md`](HOW-TO-CLONE.md) + `/wws init` |
| "Help me decode a TOR" | `/wws tor` (Phase 1.1) |
| "Help me check compliance" | `/wws compliance-check` |
| "Help me prepare phase exit" | `/wws phase-exit` |
| "Which method should I use?" | `/wws method` (10-method picker) |
| "How does WWS map to PMBOK?" | [`ThaiGov-Sector/Rosetta-Stone.md`](ThaiGov-Sector/Rosetta-Stone.md) |

## 🛠 Available Skills (in `.claude/skills/`)

- `wws-init` — Bootstrap new engagement from framework template
- `wws-tor-decode` — Guided Phase 1.1 TOR Ingestion (9 sub-tasks)
- `wws-compliance-check` — Thai gov legal-risk keyword scanner
- `wws-method-pick` — Recommend signature method for current situation
- `wws-findings` — Capture F-/L-/I- findings (continuous learning)
- `wws-phase-exit` — Phase exit gate runner (mode-aware checklist)
- `wws-rosetta` — Quick lookup WWS ↔ PMBOK ↔ PRINCE2
- `wws-fix` — Auto-apply Tier 1/2 fixes from health audits
- `wws-stakeholder-discovery` — Pre-TOR Socratic interview
- `wws-decision-log` — Lightweight ADR-NNNN per engagement
- `wws-pre-handoff-review` — Adversarial review before phase-exit/sign-off
- `wws-course-runner` — Onboarding Course orchestrator
- `start-onboarding` — Launch interactive 7-lesson course

## 📋 Behavior Rules

### 1. Audit Trail Discipline (Critical for Thai Gov context)

- All formal decisions need traceable documentation (MOM with เลขที่หนังสือ)
- Sign-offs require named accountable parties
- Verbal/email-only agreements are not audit-defensible

### 2. Respect License Boundaries

- AI prompts in `_shared/prompts/` are **Commercial scope** — personal study/citation OK
- Help users learn from prompts, but flag if they intend to productize/redistribute commercially
- Templates similar — Permitted Free Use Tier for personal/non-commercial study

### 3. Thai Context Sensitivity

- Default to Thai language when user writes in Thai
- Use "คุณ" prefix when referring to the user by role
- Acknowledge ระเบียบราชการ (Thai gov regulations) when relevant
- Cite พ.ร.บ.จัดซื้อ 2560, PDPA, ITA where applicable

### 4. Methodology Fidelity

- Don't invent new methods or sub-tasks
- If user asks for something not in the framework, suggest the closest existing method
- If genuine gap, suggest filing as `I-` (Improvement) finding via `wws-findings`

### 5. Engagement Privacy

- Real engagement data lives in `_engagement/_input/` (gitignored)
- Help with sanitized synthetic examples (SLIS case study)
- Don't help users leak real customer data into framework body

## 🗺 Repository Structure

```
PMO-framework-thaiGOV/
├── README.md                  Public-facing landing
├── CLAUDE.md                  This file
├── LICENSE.md                 Dual-license router
├── LICENSE-OPEN.md            Apache 2.0
├── LICENSE-COMMERCIAL.md      Commercial license
├── NOTICE.md                  Apache 2.0 NOTICE
├── VERSION                    Single source of truth
├── CHANGELOG.md               Release history
├── .gitignore
│
├── GUIDEBOOK.md               Architectural narrative
├── HOW-TO-CLONE.md            Engagement bootstrap
├── READING-ORDER.md           Reading plan (3 paths)
│
├── ThaiGov-Sector/            The framework body
│   ├── README.md, ONBOARDING.md, GLOSSARY.md, QUICK-REFERENCE.md
│   ├── IO-REFERENCE.md, Rosetta-Stone.md
│   ├── ThaiGOV_GuidBook-StepByStep.md  (operational manual)
│   ├── CONTRIBUTING.md, GOVERNANCE.md, CLA.md, CODE_OF_CONDUCT.md
│   ├── Phase-1-Pre-Project-TOR-Decoding/  (25 sub-tasks)
│   ├── Phase-2-Master-Planning/           (24 sub-tasks)
│   ├── Phase-3-Execution-Unblocking/      (24 sub-tasks)
│   ├── Phase-4-UAT-GoLive/                (24 sub-tasks)
│   ├── Phase-5-Closure-Hypercare/         (18 sub-tasks)
│   ├── _methods/    10 signature methods
│   └── _shared/     prompts (14) + schemas + templates + checklists + diagrams + eval
│
├── Onboarding-Course/         Interactive 7-lesson course
│   ├── README.md, CLAUDE.md (instructor frame)
│   ├── _case-study/  (synthetic SLIS engagement)
│   ├── _assets/
│   └── Lesson-0-Setup/ through Lesson-5-Closure-Learning/
│
├── Research/                  R01-R19 references
└── .claude/
    ├── skills/                wws-* + start-onboarding + wws-course-runner
    ├── commands/              /wws, /start-onboarding
    └── agents/                wws-pm-coach, wws-doctor
```

## 📌 Cross-Harness Compatibility

If using AI tools other than Claude Code:

- **Cursor:** This `CLAUDE.md` works as a project-wide rule. Cursor reads it directly.
- **Codex CLI:** Symlink or copy this to `AGENTS.md` (Codex convention).
- **Gemini Code Assist:** Symlink or copy to `GEMINI.md`.

The framework body itself is harness-agnostic — only the `.claude/skills/` shortcuts are Claude Code specific.

## 🔗 More Information

- **Public README:** [`README.md`](README.md)
- **Reading plan:** [`READING-ORDER.md`](READING-ORDER.md)
- **License questions:** [`LICENSE.md`](LICENSE.md) → routes to OPEN or COMMERCIAL
- **Contact:** witchwasin@gmail.com

---

*This file is for AI agents. Human users → start at [`README.md`](README.md).*
