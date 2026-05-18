# Eval Harness Results — Rolling Log

> Each run appends one row. Smoke mode validates schemas + fixture structure (no LLM call).
> Full eval mode (v0.5+) adds LLM submission + output diff vs golden expected.

---

## Run history

| Run | Date | Mode | Prompt | Fixture | Schemas loaded | Fixtures loaded | Status | Notes |
|---|---|---|---|---|---|---|---|---|
| 001 | 2026-05-17 | smoke | (all) | (none) | 9/9 | 0 (fixtures dir empty — v0.4.1 scaffold release) | PASS | Initial smoke run after schemas commit |

---

## How to add a row

After running `python3 runner.py --smoke` or `--all`:

1. Copy console output (PASS / FAIL summary)
2. Append row to table above with run sequence number
3. Commit alongside the prompt/schema change that triggered the run

---

## CI integration (planned v0.6+)

```yaml
# .github/workflows/eval.yml (future)
on:
  pull_request:
    paths:
      - '02-WWSFramework/ThaiGov-Sector/_shared/prompts/**'
jobs:
  eval:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 02-WWSFramework/ThaiGov-Sector/_shared/eval/runner.py --smoke
      - run: python3 02-WWSFramework/ThaiGov-Sector/_shared/eval/runner.py --all
```
