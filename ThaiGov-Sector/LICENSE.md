# License — WWS Framework (ThaiGov-Sector Edition)

**Framework Name:** WWS Framework — Witchwasin's PMO Framework
**Edition:** ThaiGov-Sector (Thai Government)
**Copyright © 2026 Witchwasin. All Rights Reserved.**
**License Model:** **Dual-License (Open Core)** · effective 2026-05-17

---

## 🚦 At a Glance — Which License Applies?

WWS Framework uses a **dual-license model**. The license that applies to a file depends on **which scope** the file belongs to:

| Scope | License | File / Folder | Inquiry needed? |
|---|---|---|---|
| **Open Core** | [`LICENSE-OPEN.md`](LICENSE-OPEN.md) — Apache License 2.0 | Methodology docs · **10 signature methods** · Phase 1 (incl. 1.1.5.5 SA Tech Assumption v1.4.0+) · checklists · diagrams · scripts · references · onboarding | ✅ Free — no contact needed |
| **Commercial** | [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md) — Custom Commercial Source-Available | AI prompts · templates · eval harness · Phase 2–5 deep methodology | ⚠️ Contact required for commercial use |

> **Default rule when unclear:** If a file does **not** carry an SPDX header (`SPDX-License-Identifier: Apache-2.0`), it is governed by the **Commercial license**. When in doubt, contact `witchwasin@gmail.com`.

---

## 1. Scope Map (file-level boundary)

### 1.1 Open Core Scope — Apache License 2.0

The following directories and files are licensed under **Apache License 2.0** (full text in [`LICENSE-OPEN.md`](LICENSE-OPEN.md)):

```
_methods/                              ← 10 signature methods + README (Tech Lead Interface added v1.3.2)
Phase-1-Pre-Project-TOR-Decoding/      ← Methodology docs (NO prompts inside · incl. 1.1.5.5 SA Tech Assumption v1.4.0+)
_shared/checklists/                    ← Phase-exit + verification checklists (incl. WBS infra v1.3.0+)
_shared/diagrams/                      ← Swimlane + flow diagrams (.puml)
_shared/scripts/                       ← Non-AI tooling shell scripts
_shared/crosswalk/                     ← Standards & legal crosswalks (ISO · PMBOK · พ.ร.บ.)
_shared/references/                    ← Curated outbound reading links (v1.3.0+)

README.md
CHANGELOG.md
QUICK-REFERENCE.md                     ← "WWS in 30 minutes" short-form guide
Rosetta-Stone.md                       ← WWS ↔ PMBOK ↔ PRINCE2 crosswalk
GLOSSARY.md
ONBOARDING.md
IO-REFERENCE.md
VERSION

CONTRIBUTING.md                        ← Scoped to Open Core
CODE_OF_CONDUCT.md                     ← Scoped to Open Core
GOVERNANCE.md                          ← Scoped to Open Core
CLA.md                                 ← Required for Open Core contributions
NOTICE.md                              ← Apache 2.0 NOTICE file
```

You may use, modify, and redistribute these files under Apache 2.0 terms (including attribution and patent grant).

### 1.2 Commercial Scope — Custom Commercial Source-Available

The following directories and files are licensed under the **Commercial License** (full text in [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md)):

```
_shared/prompts/                       ← All AI prompts (incl. 1.1.4 Ambiguity Detection · 10-14 SA Track v1.3.0-v1.4.0)
_shared/templates/                     ← Production-ready deliverable templates (incl. ADR + System Design templates v1.4.0+)
_shared/eval/                          ← LLM eval harness (3-provider · runner.py)

Phase-2-Master-Planning/               ← Master Schedule · FSD/SOW · Resource Plan (incl. 2.1.7.5 WBS Tech Review · 2.2.8.5 System Design + ADR v1.4.0+)
Phase-3-Execution-Unblocking/          ← Parallel Dev · Walkthrough · Hardware Audit (incl. 3.1.1.5 Detailed Design Review v1.4.0+)
Phase-4-UAT-GoLive/                    ← Migration · PenTest · RTM-UAT
Phase-5-Closure-Hypercare/             ← Hypercare Gap · Lessons Learned
```

Personal study, citation, and academic reference are permitted free under the Commercial License's "Permitted Free Use Tier". Commercial use requires a separate written license — contact `witchwasin@gmail.com`.

---

## 2. Why Dual-License?

WWS Framework adopts the **Open Core** pattern (the model used by GitLab, Sentry, Mattermost, MongoDB):

- **Open Core** maximizes adoption, peer review, and ecosystem trust — methodology benefits from community use.
- **Commercial Core** funds maintenance and protects defensible IP (AI prompts, eval, late-phase deep methodology).
- Adopters get a **clear cost = ฿0 path** for learning and small-scale internal use.
- Owner retains revenue path for embedding in commercial products / paid consulting / training.

---

## 3. Quick Decision Table

| What you want to do | License path | Action |
|---|---|---|
| **Read · study · learn** the methodology | Open Core | ✅ No action needed |
| **Use 10 signature methods in your engagements** | Open Core | ✅ Attribute and use |
| **Cite · quote · reference** (any scope) | Either — Commercial allows ≤200 words | ✅ Attribute per LICENSE-OPEN / LICENSE-COMMERCIAL |
| **Fork open-core for your own derivative methodology** | Open Core | ✅ Apache 2.0 — preserve NOTICE |
| **Use AI prompts in paid engagement** | Commercial | ⚠️ Contact for commercial license |
| **Embed framework in commercial product** | Commercial | ⚠️ Contact for commercial license |
| **Sell paid training using framework content** | Commercial | ⚠️ Contact for commercial license |
| **Use Phase 2–5 deep methodology in billed work** | Commercial | ⚠️ Contact for commercial license |

📞 **Commercial inquiry:** `witchwasin@gmail.com` · Subject: "WWS Framework Commercial License Inquiry"

---

## 4. Trademark

"WWS Framework" and "Witchwasin's PMO Framework" are unregistered trademarks of the Owner. **Trademark rights are NOT granted by either license.** Use of the marks in commercial contexts, in connection with Your own products or services, or in a manner that suggests endorsement, requires written permission.

This is consistent with industry practice (Apache, Linux, Kubernetes all separate code license from trademark policy).

---

## 5. Patent Grant

Apache 2.0 (Open Core) includes an explicit patent grant from Owner to recipients for the open-core scope (see [`LICENSE-OPEN.md`](LICENSE-OPEN.md) Section 3).

The Commercial License does not include an automatic patent grant — patent rights are negotiated as part of the commercial license agreement.

---

## 6. Contributions

Contributions are accepted **only to the Open Core scope** (see Section 1.1). All contributors must sign the [Contributor License Agreement (CLA)](CLA.md), which grants Owner the right to redistribute the contribution under both Open Core and Commercial licenses (industry-standard dual-license CLA pattern).

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`GOVERNANCE.md`](GOVERNANCE.md) for process.

---

## 7. No Warranty · Limitation of Liability

Both LICENSE-OPEN.md and LICENSE-COMMERCIAL.md include warranty disclaimers and liability limitations. The Framework is provided **"AS IS"**. You assume all risk of use.

See the respective license files for full terms.

---

## 8. Governing Law

- **Open Core (Apache 2.0):** governed by Apache 2.0's terms.
- **Commercial:** governed by the laws of the **Kingdom of Thailand** · disputes resolved by TAI arbitration in Bangkok (Thai language).

---

## 9. IP Ownership Declaration

The Owner asserts the Framework as personal intellectual property under พ.ร.บ.ลิขสิทธิ์ 2537 มาตรา 6 + 8, developed on personal time using personal resources, strictly separated from any third-party engagement scope.

Full statement: held in author's private records

The Owner retains sole rights to: modify · sublicense · sell · transfer · open-source · change license model.

---

## 10. Contact

| Purpose | Email |
|---|---|
| Commercial license inquiry | `witchwasin@gmail.com` (subject: "WWS Framework Commercial License") |
| Open Core questions / contribution | `witchwasin@gmail.com` |
| Legal / dispute notice | `witchwasin@gmail.com` |

---

## 📜 License Model History

| Version | Date | Change |
|---|---|---|
| 1.0 (Custom Commercial) | 2026-05-17 | Initial single license — Custom Commercial Source-Available |
| 1.1 | 2026-05-17 | Section 12 added — Data Residency Disclaimer |
| 1.2–1.3 | 2026-05-17 | Section 13 — IP Ownership Declaration |
| **2.0 (Dual-License Open Core)** | **2026-05-17** | **Restructured — Apache 2.0 open core + Custom Commercial · `LICENSE-OPEN.md` + `LICENSE-COMMERCIAL.md` · boundary preserves AI prompt moat** |

---

> 🛡️ **Legal Notice:** This dual-license structure was drafted by the Owner as a working framework. It is **NOT** a substitute for legal counsel. Before relying on either license for a commercial engagement, dispute, or contract negotiation, consult a qualified Thai attorney.

**END OF LICENSE ROUTER · See `LICENSE-OPEN.md` and `LICENSE-COMMERCIAL.md` for binding terms.**
