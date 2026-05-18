# 5.2 Lessons Learned & AI Knowledge Base

> **Mission:** Capture knowledge → feed AI KB → make Phase 1 (next project) smarter
> **R05 finding:** ต้องระบุ vector DB + RAG architecture choice

---

## 🎯 What & When

- **Trigger:** End of project / quarterly milestone
- **Owner:** PM + AI Engineer
- **Effort:** 1-2 สัปดาห์ post-hypercare

## 📥 Inputs

- Incident log (Phase 5.1)
- RAID log (all phases)
- Decision log
- Change request log
- KPI vs. objective measurement
- Stakeholder feedback
- Final PIR

## 📤 Outputs

- `lessons-learned.md` — structured (what worked / didn't / why)
- `pir-report.docx` — formal PIR
- `improvement-recommendations.md`
- `vector-db-ingestion.log` — what's indexed into AI KB
- `pattern-library-update.md` — new patterns + anti-patterns discovered

## 🤖 AI Strategy

**Architecture decision (to specify v0.2):**
- Vector DB: Pinecone / Weaviate / Qdrant / local (Chroma, LanceDB)
- Embedding model: OpenAI / Cohere / local
- RAG framework: LangChain / LlamaIndex / custom
- Update cadence: per-project / quarterly batch
- Access control: who can query KB

## ✅ Sub-tasks (detailed)

1. **5.2.1 Lessons Learned Session** — structured workshop with team
2. **5.2.1 Data Collection** — extract from all logs
3. **5.2.3 Pattern Identification** — recurring success/failure pattern
4. **5.2.4 PIR Drafting** — formal review document
5. **5.2.5 Improvement Action Logging** — for framework v.next
6. **5.2.6 AI KB Ingestion** — index into vector DB
8. **5.2.8 Knowledge Distribution** — share with team + next project's Phase 1

## 🎯 Exit Criteria

- Lessons Learned signed off by team
- PIR delivered to customer (if contract requires)
- AI KB updated + queryable
- Method library updated (if applicable)
- Improvement actions in framework backlog

## ⚠️ Anti-patterns

- ❌ Lessons Learned เป็น meeting แล้วลืม — ต้อง action + index
- ❌ PIR เป็น blame session — focus on system, not people
- ❌ AI KB ที่ไม่มี governance — accuracy decay over time

## 🚧 Status

v0.2.0 — Sub-tasks detailed (RAG architecture: pgvector + BGE-M3 — see 5.2.6)
