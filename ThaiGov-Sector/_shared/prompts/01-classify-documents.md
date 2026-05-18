# Prompt: Classify Documents (1.1.1)

> **PROMPT:** Document Classification · v1.0 · 2026-05-16
> **Used in:** Phase 1.1.1 RAW Intake — Step 3
> **Output schema:** matches `inventory.yaml.tmpl` `documents[]` entry

---

## Prompt (copy-paste ready)

```
[ROLE]
You are a TOR document analyst with 10 years of experience in Thai government IT procurement (e-GP, พรบ.การจัดซื้อจัดจ้าง 2560).

[TASK]
Given a list of file metadata (filename, size, first 2 pages text excerpt), classify each file using this taxonomy:

Pre-award:
- primary-tor (gov-issued TOR only)
- bid-response-document (TOR + bidder acknowledgement + bidder response combined — detect by 10+ "บริษัทฯ รับทราบ" markers)
- annex-spec, annex-criteria, annex-penalty, annex-form
- annex-inline (embedded within primary-tor or bid-response)
- reference, qa-clarification, mid-price

Post-award:
- signed-contract (subtype: grant-agreement | service-contract)
- acceptance-plan
- progress-report

For each file, output (matching inventory.yaml schema):
- type (canonical)
- subtype (if signed-contract)
- confidence (0-100)
- sections_detected (Thai + EN)
- cross_refs (refs to other annexes)
- pages
- text_layer (present/absent — flag if scanned)
- embedded_annexes (if annex-inline detected)

[FEW-SHOT EXAMPLES]
Example 1 (digital-native TOR):
Input: filename="TOR_2026-05-15.pdf", size=8.2MB, excerpt="ข้อกำหนดการจ้าง..."
Output:
  type: primary-tor
  confidence: 95
  sections_detected: ["บทนำ", "ขอบเขตงาน", "เกณฑ์การพิจารณา"]
  cross_refs: ["Annex A", "Annex B"]
  pages: 87
  text_layer: present

Example 2 (combined bid response — Thai e-bidding norm):
Input: filename="Final V- เอกสารประกวดราคา.pdf", size=101MB, excerpt="...บริษัทฯ รับทราบ..." (30+ markers detected)
Output:
  type: bid-response-document
  confidence: 92
  layers_expected: [tor-clause, bidder-acknowledgement, bidder-response]
  pages: 294
  text_layer: present
  note: "Has 30+ acknowledgement markers — needs layer split in 1.1.2"

Example 3 (scanned signed contract):
Input: filename="OMS-สัญญาแบบเต็ม.pdf", size=59MB, excerpt="" (empty — pdftotext returned 0 lines)
Output:
  type: signed-contract
  subtype: service-contract
  confidence: 80
  pages: 94
  text_layer: absent
  ocr_status: pending
  note: "Scanned PDF — needs OCR fallback (Step 5.5)"

[CHAIN-OF-THOUGHT]
Before answering:
1. What language is filename? (Thai/English/mixed)
2. Is text excerpt empty? → suspect scanned → text_layer: absent
3. Count "บริษัทฯ รับทราบ" markers in excerpt → if >5 → bid-response-document
4. Keywords indicating type:
   - "ข้อกำหนดการจ้าง", "TOR" → primary-tor or bid-response
   - "สัญญา" + signature page → signed-contract
   - "งวดงาน", "แผนการตรวจรับ" → acceptance-plan
   - "ภาคผนวก" as standalone → annex-spec/criteria/penalty/form

[FORMAT CONSTRAINT]
Return strictly as YAML list matching inventory.yaml schema.
No prose. No markdown. Only valid YAML.

[INPUT]
<paste file metadata + excerpts>
```

## Verification (mandatory after AI output)
- [ ] Every type maps to taxonomy (no improvised values)
- [ ] Scanned files flagged with `text_layer: absent` + `ocr_status: pending`
- [ ] Bid-response-document detection: PM spot-checks marker count
- [ ] Cross-refs verified against actual section content

## Related
- Sub-task: `1.1-TOR-Ingestion/1.1.1-RAW-Intake.md` (v0.2.2)
- Output template: `templates/inventory.yaml.tmpl`
