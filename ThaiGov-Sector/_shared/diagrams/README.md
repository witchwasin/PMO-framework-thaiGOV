# Visualization Layer — Swimlane Activity Diagrams

> 6 PlantUML diagrams ที่ map flow ของแต่ละ phase + master flow ของทั้ง framework
> **Status:** v0.4.0 (2026-05-17) — initial set
> **Render target:** Lark Docs (strict parser — diagrams ผ่าน 11 mandatory rules ของ `swimlane` skill)

---

## 📊 Diagrams

| File | Scope | Persona shown | Methods touchpoints |
|---|---|---|---|
| [`master-flow.puml`](master-flow.puml) | All 5 phases · adoption sequence 1→5→2→4→3 | All 5 personas (rotation) | 10 methods at their primary phase (Committee De-risking added v1.1.0 · Tech Lead Interface added v1.3.2 · .puml regen pending) |
| [`phase-1-swimlane.puml`](phase-1-swimlane.puml) | Phase 1 Pre-Project & TOR Decoding | Curious Learner | Stealth-Discovery · 50-Reports-Method · Hypercare-Gap-Analysis (pre-sign) · Undercover-Audit |
| [`phase-2-swimlane.puml`](phase-2-swimlane.puml) | Phase 2 Master Planning | Co-Designer | Time-Box-Method · 50-Reports-Method · Walkthrough-Approval |
| [`phase-3-swimlane.puml`](phase-3-swimlane.puml) | Phase 3 Execution & Unblocking | QA Sampling Visitor | **Walkthrough-Approval (primary home)** · Time-Box-Method · Black-Box-Initiative · Undercover-Audit |
| [`phase-4-swimlane.puml`](phase-4-swimlane.puml) | Phase 4 UAT & Go-Live | User Proxy Visitor | Undercover-Audit · Walkthrough-Approval (UAT variant) · Time-Box-Method |
| [`phase-5-swimlane.puml`](phase-5-swimlane.puml) | Phase 5 Closure & Hypercare | Coach | **Hypercare-Gap-Analysis (primary home)** · Walkthrough-Approval |

---

## 🎨 How to render

### Lark Docs (target environment)

1. เปิด Lark Docs
2. Insert → Diagram → PlantUML
3. Paste content จาก `.puml` file
4. Save → diagram จะ render พร้อม swimlane colors

> **ห้ามแก้** content ใน Lark Docs editor · แก้ที่ source file นี้แล้ว re-paste · ป้องกัน drift

### PlantUML CLI (local preview)

```bash
# Install plantuml (one-time)
brew install plantuml   # macOS

# Render to PNG
plantuml master-flow.puml -tpng

# Render to SVG (better for embedding)
plantuml *.puml -tsvg
```

---

## ✅ Rule Compliance (auto-verified)

ทุกไฟล์ผ่าน 11 mandatory rules ของ `swimlane` skill:

| # | Rule | Verified |
|---|---|---|
| 1 | FLAT CODE 100% (no leading whitespace) | ✅ |
| 2 | NO AMPERSAND (`&` → `and`) | ✅ |
| 3 | START KEYWORD after first swimlane | ✅ |
| 4 | SINGLE-LINE ACTION (no multi-line `:...;`) | ✅ |
| 5 | ELSEIF WITH LABEL | ✅ (no elseif used) |
| 6 | NO LEGEND BLOCK (comment block instead) | ✅ |
| 7 | SAFE ASCII (no special Unicode) | ✅ |
| 8 | SKINPARAM LAYOUT BLOCK (3 lines after `@startuml`) | ✅ |
| 9 | DETACH for dead-end · single `stop` at end | ✅ |
| 10 | MAX 2 ELSEIF per chain | ✅ (no chains) |
| 11 | TEXT WIDTH ≤ 35 chars per line | ✅ |

**Re-run verification after any edit:**

```bash
cd 02-WWSFramework/ThaiGov-Sector/_shared/diagrams
for f in *.puml; do
  echo "=== $f ==="
  echo "R1:" $(grep -c '^[[:space:]]' "$f")
  echo "R2:" $(grep -c '&' "$f")
  echo "R3:" $(grep -c '^start$' "$f")
  echo "R4:" $(grep '^:' "$f" | grep -vc ';$')
  echo "R8:" $(grep -c 'skinparam conditionStyle inside' "$f")
  echo "R9:" $(grep -c '^stop' "$f")
done
```

Expected: R1=R2=R4=0 · R3=R8=R9=1 per file

---

## 🔗 Cross-References

- **Method library:** [`../../_methods/`](../../_methods/) — 10 method files referenced by these diagrams
- **Phase READMEs:** each phase README embeds a pointer to its swimlane (`Phase-{N}-*/README.md`)
- **Swimlane skill:** `.claude/skills/swimlane/SKILL.md` (11 mandatory rules)

---

## 📜 Roadmap

- **v0.4.1+** — Component-level swimlanes (per 13 components · ~13 additional .puml files) · deferred until needed
- **v1.0.0** — Update diagrams to reflect field-test learnings · multi-engagement maturity
