<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# How to Clone WWS Framework — สำหรับ Engagement ใหม่

> **Audience:** PM, SA, Tech Lead, consultancy team · adopters of this framework
> **Goal:** เริ่ม engagement ใหม่จาก framework template ในเวลา ~15-30 นาที
> **Edition:** ThaiGov-Sector v1.4.5
> **License:** Open Core (Apache 2.0) — see [`LICENSE.md`](LICENSE.md)

---

## ⚡ TL;DR

```bash
# 1. Clone framework
git clone https://github.com/witchwasin/PMO-framework-thaiGOV.git my-engagement
cd my-engagement

# 2. Reset git history (your engagement starts fresh)
rm -rf .git
git init

# 3. Create engagement scaffold (private inputs)
mkdir -p _engagement/_input _engagement/_output _engagement/_findings

# 4. Drop TOR + contracts into _engagement/_input/ (already gitignored)

# 5. Optional: run interactive onboarding course first if new to framework
#    (requires Claude Code CLI: https://claude.com/claude-code)
claude
> /start-onboarding

# 6. Or jump straight to Phase 1 TOR Decode
> /wws tor
```

---

## 📋 What This Repo Gives You

When you clone this repo, you get:

- ✅ **Framework body** — 5 phases × 13 components × 117+ sub-tasks
- ✅ **10 Signature Methods** ([`ThaiGov-Sector/_methods/`](ThaiGov-Sector/_methods/))
- ✅ **AI orchestration** — 14 prompts + JSON schemas + eval harness
- ✅ **Templates** — RAID, MOM, RTM, Business-Case, Risk-Register, DPIA, etc.
- ✅ **Phase exit checklists** — mode-aware (live+bid · live+audit · historical+audit · historical+learning)
- ✅ **Onboarding Course** — interactive 7-lesson course (3-3.5 hr)
- ✅ **Step-by-step operational manual** ([`ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md`](ThaiGov-Sector/ThaiGOV_GuidBook-StepByStep.md))
- ✅ **Claude Code skills** — `/wws tor`, `/wws compliance-check`, `/wws phase-exit`, etc.
- ✅ **License model** — Open Core (Apache 2.0) + Commercial routing

What's NOT in this repo (deliberately):

- ❌ Owner's portfolio, memory, or personal hub data
- ❌ Real customer/engagement data
- ❌ Owner's git history (the public repo has its own history)

---

## 🅰 Standard Workflow — Clone for Engagement

### Step 1 — Create engagement folder

```bash
# Suggested folder naming: YYYY-AgencyShortcode-ProjectName
ENGAGEMENT="2026-DITP-OMS"
mkdir "$ENGAGEMENT" && cd "$ENGAGEMENT"
```

### Step 2 — Clone framework

```bash
git clone https://github.com/witchwasin/PMO-framework-thaiGOV.git .

# Verify
ls -la
# Should see: ThaiGov-Sector/  Onboarding-Course/  .claude/  README.md  GUIDEBOOK.md  etc.
```

### Step 3 — Reset git history (your engagement starts fresh)

```bash
rm -rf .git
git init
git add -A
git commit -m "feat: bootstrap WWS Framework v1.4.5 for $ENGAGEMENT"
```

### Step 4 — Create engagement scaffold

```bash
mkdir -p _engagement/_input    # TOR, contracts, MOMs (private)
mkdir -p _engagement/_output   # Generated artifacts (RTM, FSD, etc.)
mkdir -p _engagement/_findings # F-/L-/I- per-engagement learnings
```

> All `_engagement/*` paths are gitignored by default — see [`.gitignore`](.gitignore)

### Step 5 — Configure LLM provider (for AI augmentation)

Edit `ThaiGov-Sector/_shared/eval/config.yaml`:

```yaml
provider: anthropic     # or 'openai' or 'ollama'
model: claude-sonnet-4-5
api_key_env: ANTHROPIC_API_KEY
```

```bash
# Smoke test
cd ThaiGov-Sector/_shared/eval
python3 run-eval.py --smoke
```

### Step 6 — Onboard your team

If team members are new to WWS:

```bash
# Open Claude Code in the cloned repo
claude

# Trigger the interactive 7-lesson course
> /start-onboarding
```

→ ~3-3.5 hr · covers Phase 0.5 Prelude + Phase 1-5 walkthroughs with synthetic SLIS engagement

Or self-paced reading:

- [`README.md`](README.md) — Repo overview
- [`GUIDEBOOK.md`](GUIDEBOOK.md) — Narrative on Why + Problems + Solutions
- [`READING-ORDER.md`](READING-ORDER.md) — 3-path reading plan
- [`ThaiGov-Sector/ONBOARDING.md`](ThaiGov-Sector/ONBOARDING.md) — First-day briefing

### Step 7 — Drop TOR + start Phase 1

```bash
# Drop TOR into _engagement/_input/ (gitignored)
cp /path/to/TOR.pdf _engagement/_input/

# Open Claude Code
claude

# Run Phase 1 TOR Decode (9 sub-tasks · ~3-5 days)
> /wws tor
```

→ Phase 1.1 produces RTM, ambiguity log, stakeholder map, glossary, etc. See [`ThaiGov-Sector/Phase-1-Pre-Project-TOR-Decoding/`](ThaiGov-Sector/Phase-1-Pre-Project-TOR-Decoding/) for sub-task detail.

---

## 🔁 Per-engagement Patterns

### Pattern 1 — Single-engagement Repo

Each Thai gov engagement gets its own git repo cloned from this framework:

```
~/projects/2026-DITP-OMS/         (clone of PMO-framework-thaiGOV)
~/projects/2026-MOPH-EHR/         (another clone)
~/projects/2027-MOI-License/      (yet another)
```

Pros: clean separation, easy audit per engagement
Cons: framework updates need re-syncing per repo

### Pattern 2 — Multi-engagement Consultancy Repo

If you run a consultancy with 2+ engagements simultaneously, keep one parent repo with multiple engagement folders:

```
~/projects/wws-engagements/
├── ThaiGov-Sector/      (symlink or submodule of PMO-framework-thaiGOV)
├── 2026-DITP-OMS/
│   └── _engagement/
├── 2026-MOPH-EHR/
│   └── _engagement/
└── 2027-MOI-License/
    └── _engagement/
```

```bash
# Symlink approach
mkdir wws-engagements && cd wws-engagements
git clone https://github.com/witchwasin/PMO-framework-thaiGOV.git
ln -s PMO-framework-thaiGOV/ThaiGov-Sector framework
mkdir -p 2026-DITP-OMS/_engagement/{_input,_output,_findings}
```

```bash
# Submodule approach (better for sync)
git init wws-engagements && cd wws-engagements
git submodule add https://github.com/witchwasin/PMO-framework-thaiGOV.git framework
mkdir -p 2026-DITP-OMS/_engagement
```

---

## 🔄 Keeping Framework Up-to-date

When the framework releases a new version:

```bash
# In your engagement clone
cd ~/projects/2026-DITP-OMS

# Add the framework as a remote (one time)
git remote add upstream https://github.com/witchwasin/PMO-framework-thaiGOV.git

# Pull framework updates (review before merge)
git fetch upstream
git diff main upstream/main -- ThaiGov-Sector/  # see what changed
git merge upstream/main --allow-unrelated-histories  # merge if happy
```

> ⚠️ **Heads up:** Your engagement-specific files in `_engagement/` won't be touched (they're not in the framework). But if you edited framework files (`ThaiGov-Sector/*`), merge conflicts may arise. Prefer to keep framework files unmodified — file overrides in `_engagement/_overrides/` if needed.

---

## 🛡 Privacy & License

### Privacy reminder

- ✅ `_engagement/*` is gitignored — your TOR, contracts, MOMs stay private
- ✅ Framework body (everything outside `_engagement/`) is public per Open Core license
- ⚠️ Don't accidentally commit real customer data into `ThaiGov-Sector/` or anywhere outside `_engagement/`

### License

This framework uses dual-license (Open Core):

- **Open Core (Apache 2.0)** — methodology, methods, checklists, references → free, adapt
- **Commercial** — AI prompts, templates, eval harness → personal study OK, productize requires license

Personal study/citation = Permitted Free Use Tier. See [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md) § 2 for boundaries.

Commercial inquiries: witchwasin@gmail.com (subject: "WWS Commercial License Inquiry")

---

## 🆘 Troubleshooting

| Problem | Solution |
|---|---|
| `/wws` skills not loading | Verify Claude Code installed + `.claude/skills/wws-*` exists |
| `start-onboarding` skill not found | Run `git pull` to ensure latest, or check `.claude/skills/wws-course-runner/` |
| AI prompt eval failing | Check `ThaiGov-Sector/_shared/eval/config.yaml` provider + API key |
| Phase exit checklist not matching mode | Mode-aware checklists in `ThaiGov-Sector/_shared/checklists/phase-N-exit.md` (`live+bid` is default) |

For deeper issues, see [`Onboarding-Course/Lesson-0-Setup/qa.md`](Onboarding-Course/Lesson-0-Setup/qa.md) (6 common stuck points).

---

## 📞 Contact

- General questions: witchwasin@gmail.com
- Bug reports: GitHub Issues
- Commercial: witchwasin@gmail.com (subject: "WWS Commercial License Inquiry")

---

*WWS Framework — ThaiGov Edition · v1.4.5*
