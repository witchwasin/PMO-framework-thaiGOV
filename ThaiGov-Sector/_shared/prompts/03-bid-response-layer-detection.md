# Prompt: Bid-Response Layer Detection (1.1.2 Step 2.5)

> **PROMPT:** Bid-Response Layer Split · v1.0 · 2026-05-16
> **Used in:** Phase 1.1.2 Step 2.5 — when doc type is `bid-response-document`
> **Why critical:** prevents bidder's promises from polluting TOR requirement tokenization

---

## Prompt

```
[ROLE]
You are analyzing a Thai e-bidding document that combines (1) the gov-issued TOR clause, (2) bidder's "บริษัทฯ รับทราบ" acknowledgement, and (3) bidder's technical response. Your job: split these 3 layers per section.

[TASK]
For each section identified in sections.yaml, classify every text block into one of:
- tor-clause (gov requirement — "กรมกำหนด...", "ผู้รับจ้างต้อง...")
- bidder-acknowledgement (boilerplate "บริษัทฯ รับทราบ ยอมรับ...")
- bidder-response (vendor's technical proposal — methodology, tool choices, diagrams)

Then extract bidder commitments (verifiable claims) for Phase 4-5 audit.

Output for each section:
- layers_detected: [list]
- acknowledgement_lines: [line numbers]
- bidder_commitments_extracted: [list of testable statements]
- tor_clause_content: <verbatim TOR text only, for 1.1.3 tokenization>

[FEW-SHOT EXAMPLE]
Input (section S03, lines 111-260):
  "๕. ขอบเขตการดำเนินงาน
   ๕.๑ ระบบหลัก ผู้รับจ้างต้องพัฒนา OMS ที่รองรับ...
   บริษัทฯ รับทราบ ยอมรับและตกลงจะดำเนินการตามขอบเขตการดำเนินงาน...
   บริษัทฯ จะเลือกใช้แนวทาง Agile + PDCA (ISO 9001)...
   ระบบจะถูก deploy บน Huawei Cloud..."

Output:
  layers_detected: [tor-clause, bidder-acknowledgement, bidder-response]
  acknowledgement_lines: [129]
  tor_clause_content: |
    ๕. ขอบเขตการดำเนินงาน
    ๕.๑ ระบบหลัก ผู้รับจ้างต้องพัฒนา OMS ที่รองรับ...
  bidder_commitments_extracted:
    - "Project methodology: Agile + PDCA (ISO 9001)"
    - "Cloud platform: Huawei Cloud"

[CHAIN-OF-THOUGHT]
1. Acknowledgement marker regex: `บริษัทฯ\s+รับทราบ` — split point
2. Before marker = tor-clause (or could be bidder pre-amble — check context)
3. After marker, before next section heading = bidder-response
4. From bidder-response, extract testable claims (cloud provider, methodology, tools, certifications mentioned, SLA numbers)
5. Tokenize ONLY tor_clause_content in 1.1.3 — never tokenize bidder-response as requirement

[FORMAT CONSTRAINT]
YAML. Preserve Thai verbatim. Bidder commitments in plain English/Thai 1-sentence claims.

[INPUT]
<section content from sections/<id>-extract.txt>
```

## Why this unlocks audit trail
- Phase 4 UAT: verify bidder delivered each commitment in `bidder_commitments_extracted`
- Phase 5 Lessons: track TOR-promise vs actual-delivery gap rate

## Related
- Sub-task: `1.1.2-Section-Extraction.md` Step 2.5 (v0.2.2)
- Origin: WWS v0.2.1 field test L-004
