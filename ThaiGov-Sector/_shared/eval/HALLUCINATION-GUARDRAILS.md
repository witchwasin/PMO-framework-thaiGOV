# Hallucination Guardrails — Measurable Criteria

> **License scope:** Commercial (see [`../../LICENSE-COMMERCIAL.md`](../../LICENSE-COMMERCIAL.md))
> **Companion script:** [`guardrails.py`](guardrails.py)
> **Companion CI:** `.github/workflows/wws-prompt-eval-{smoke,live}.yml`

---

## 🎯 Why this exists

LLM prompts processing TOR / customer requirements **must not fabricate**. The cost of fabricated output is:

- **Audit defense fail** — auditor finds artifact ที่ไม่ trace กลับไป TOR
- **Penalty exposure** — wrong requirement → wrong delivery → ค่าปรับ
- **Reputation damage** — customer reads AI-generated text แล้วเจอเนื้อหาผิด

→ Guardrails = **measurable contract** ระหว่าง prompt design + actual output · ที่ CI สามารถ enforce ได้.

---

## 4 Guardrails (CI-enforced)

### Guardrail 1 — Strict Schema (no `additionalProperties: true`)

**Rule:** Every prompt's output JSON Schema must have `additionalProperties: false` at top level (or strict typing equivalent).

**Why:** If schema allows extra properties, LLM can invent fields ที่ไม่ได้อยู่ใน prompt spec → hallucinated data slips through validation.

**Detection:** `guardrails.py --strict` scans schema files, fails on any `additionalProperties: true`.

**Remediation:** Set `additionalProperties: false` in schema · move legitimate extras to explicit named fields.

---

### Guardrail 2 — Source Reference Required (`source_ref` / `ref`)

**Rule:** Prompts that process TOR content **must** emit a `source_ref` (or `ref`) field per item, pointing back to the source location.

**Applies to (REQUIRE_SOURCE_REF set):**
- `02-section-extraction` — every section needs origin line/page
- `03-bid-response-layer-detection` — every flagged section
- `04-requirement-tokenization` — every req tokenized
- `05-ambiguity-detection` — every flagged ambiguity
- `06-glossary-extraction` — every term + first occurrence
- `07-stakeholder-extraction` — every stakeholder + first mention
- `09-compliance-check` — every compliance pointer

**Why:** Without source_ref, a PM cannot verify the LLM's claim. The output becomes "trust me" → unverifiable → unauditable.

**Detection:** `guardrails.py --strict` checks schema for `source_ref` (or `ref`) presence per prompt.

**Remediation:** Add `source_ref` field to schema. Update prompt to require model emit it. Reject outputs without it.

---

### Guardrail 3 — Confidence Field (Threshold-able)

**Rule:** Prompts where ambiguity is intrinsic must emit `confidence` (float 0-1 or enum high/medium/low) per item.

**Applies to (REQUIRE_CONFIDENCE set):**
- `01-classify-documents` — document type classification
- `05-ambiguity-detection` — ambiguity flagging
- `09-compliance-check` — regulatory mapping

**Why:** PM workflow needs to **threshold** outputs — high confidence = auto-accept, low confidence = human review. Without confidence, every output requires manual review (defeats AI augmentation).

**Detection:** `guardrails.py --strict` checks schema for `confidence` field.

**Remediation:** Add `confidence` field. Document threshold convention in prompt (e.g., "0.7 = human review trigger").

---

### Guardrail 4 — Empty-Array Tolerance (No Forced Fabrication)

**Rule:** Output schemas must allow empty arrays for "no match found" cases. Avoid `minItems: 1` on result arrays unless the prompt's contract guarantees at least one match.

**Why:** If schema requires ≥1 item, the LLM will **fabricate** to avoid validation failure. "Find ambiguities" with no ambiguities should return `[]`, not `[fabricated_ambiguity]`.

**Detection:** `guardrails.py --strict` warns on `minItems ≥ 1` at result array level.

**Remediation:** Remove `minItems` from result arrays · update prompt to explicitly allow "no match → empty array".

---

## Baseline Mechanism (ratcheting)

To prevent CI from breaking on existing schemas that don't yet meet all guardrails, `guardrails.py` includes `BASELINE_ALLOW` — a hardcoded set of (prompt, kind) tuples for **known-acknowledged gaps**.

**Behavior:**
- New gap not in baseline → fail (CI blocks merge)
- Gap in baseline → warning (CI passes · displays "BASELINE")
- When a baseline gap is fixed → **remove from BASELINE_ALLOW** to prevent regression

**Current baseline (2026-05-17 v1.2.2 dual-license cut):**
- `02-section-extraction` · source — schema lacks explicit source field at item level
- `09-compliance-check` · source — schema lacks source citation
- `09-compliance-check` · confidence — schema lacks confidence threshold field

→ Roadmap: clear these 3 within v1.3 schema refresh.

This is the standard ratchet pattern (mypy, eslint, rubocop all use similar). New code held to high bar · existing code improved over time.

---

## Companion: Output Validation (post-eval)

When live eval runs (`wws-prompt-eval-live.yml`), `guardrails.py --against-outputs` validates that **actual LLM outputs** in `expected/<prompt>/*.json` conform to:

- All guardrails above
- `source_ref` actually populated (not empty string / null)
- Confidence field has parseable value

Output failures → CI fails the live-eval workflow.

---

## Measurable Metrics

After each CI run, eval emits:

| Metric | Source | Target |
|---|---|---|
| **Schema coverage** | `# of prompts with schema / total prompts` | 100% |
| **Guardrail pass rate** | `# of guardrails passed / total checked` | 100% |
| **Source-ref presence (live)** | `# outputs with source_ref / total items` | ≥ 95% |
| **Confidence distribution** | Histogram of confidence values | No spike at 1.0 (= overconfidence flag) |
| **Empty-array correct handling** | `# empty arrays produced / # expected empty` | ≥ 90% |

Track over time in `results.md` (artifact).

---

## Roadmap (v1.3 +)

- [ ] Semantic-similarity check: compare LLM output ↔ TOR source text · flag drift > threshold
- [ ] Cross-prompt consistency: same entity in 2 prompts should align (e.g., stakeholder name)
- [ ] Versioned prompt regression: `git diff` previous prompt version · re-run eval · alert on metric drop
- [ ] Provider-comparison: same fixture × 3 providers · variance metric

These require live LLM access · staged for v1.3 after team feedback.

---

## Why this is novel (per scorecard Real Strength #2)

Per scorecard `2026-05-17_ThaiGov-Readiness-Scorecard.html` Dimension 3 (AI Augmentation Maturity):

> "PMBOK/PRINCE2/USDS **ยังไม่มี AI layer เลย**. นี่คือ 5-year lead ถ้า maintain ดี."

Adding **measurable, CI-enforced guardrails** keeps that lead defensible. Competitors who add AI later will start without guardrails → first-mover wins on quality trust.

---

## How to Apply (developer workflow)

When adding a new prompt:

1. Create prompt in `_shared/prompts/NN-name.md`
2. Create schema in `_shared/prompts/schemas/NN-name.schema.json`
   - Set `additionalProperties: false`
   - Add `source_ref` if processing TOR content (extend REQUIRE_SOURCE_REF in guardrails.py)
   - Add `confidence` if intrinsic ambiguity (extend REQUIRE_CONFIDENCE)
   - Don't force `minItems: 1` on result arrays
3. Run `python guardrails.py --strict` locally before commit
4. CI runs same check on PR · merge blocked on failure
5. After merge, manually trigger `wws-prompt-eval-live.yml` to validate real LLM output

---

**END** · Commercial scope · update REQUIRE_SOURCE_REF / REQUIRE_CONFIDENCE in guardrails.py when adding prompts.
