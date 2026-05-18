# Glossary — Thai Government IT Project

> ศัพท์เฉพาะ + acronym ที่ใช้บ่อยในงานรัฐไทย — ใช้เป็น reference เพื่อเลี่ยงเข้าใจผิด

---

## 📜 กฎหมาย / ระเบียบ

| Term | ขยายความ | Note |
|---|---|---|
| **พ.ร.บ.จัดซื้อจัดจ้าง 2560** | พระราชบัญญัติการจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560 | กรอบกฎหมายหลักของจัดซื้อรัฐ |
| **ระเบียบกระทรวงการคลัง** | ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560 | คู่กับ พ.ร.บ. — รายละเอียดวิธีปฏิบัติ |
| **PDPA** | Personal Data Protection Act — พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคล 2562 | ต้องคำนึงถึงเมื่อจัดการ data รัฐ |
| **ITA** | Integrity & Transparency Assessment | การประเมินคุณธรรมและความโปร่งใส ป.ป.ช. |
| **ระเบียบสำนักนายกฯ งานสารบรรณ** | ระเบียบสำนักนายกรัฐมนตรีว่าด้วยงานสารบรรณ พ.ศ. 2526 (+ ฉบับ 4 พ.ศ. 2564 digital) | format หนังสือราชการ |
| **มติ ครม.** | มติคณะรัฐมนตรี | resolutions ที่ผูกพันหน่วยงาน |

## 🏛️ หน่วยงาน

| Term | ขยายความ |
|---|---|
| **DGA** | สำนักงานพัฒนารัฐบาลดิจิทัล (Digital Government Development Agency) |
| **กรมบัญชีกลาง** | The Comptroller General's Department — ดูแล e-GP |
| **e-GP** | Electronic Government Procurement — ระบบจัดซื้อจัดจ้างภาครัฐ |
| **สตง.** | สำนักงานการตรวจเงินแผ่นดิน — Office of the Auditor General |
| **ป.ป.ช.** | คณะกรรมการป้องกันและปราบปรามการทุจริตแห่งชาติ |
| **ก.พ.ร.** | สำนักงานคณะกรรมการพัฒนาระบบราชการ |
| **NACC** | = ป.ป.ช. (English) |

## 📄 เอกสาร / Deliverable

| Term | ขยายความ |
|---|---|
| **TOR** | Terms of Reference — ขอบเขตของงาน (เอกสารหลักของจัดซื้อรัฐ) |
| **SOW** | Statement of Work |
| **FSD** | Functional Specification Document |
| **TS** | Technical Specification |
| **BOQ** | Bill of Quantities |
| **RTM** | Requirement Traceability Matrix |
| **RAID** | Risks · Assumptions · Issues · Dependencies log |
| **MOM** | Minutes of Meeting |
| **PIR** | Post-Implementation Review |
| **EA** | Enterprise Architecture |
| **WBS** | Work Breakdown Structure |
| **OBS** | Organizational Breakdown Structure |

## 🔄 Process / Methodology

| Term | ขยายความ |
|---|---|
| **PMBOK** | Project Management Body of Knowledge (PMI) |
| **SDLC** | Software Development Life Cycle |
| **CPM** | Critical Path Method |
| **EVM** | Earned Value Management |
| **CPI / SPI** | Cost / Schedule Performance Index |
| **UAT** | User Acceptance Test |
| **SIT** | System Integration Test |
| **PenTest** | Penetration Test |
| **Hypercare** | ช่วงดูแลใกล้ชิดหลัง go-live |

## 🇹🇭 ราชการศัพท์ทั่วไป

| Term | ขยายความ |
|---|---|
| **ตรวจรับ** | Acceptance — คณะกรรมการตรวจรับ deliverable |
| **คณะกรรมการ** | Committee — มักมีหลายชุด (ตรวจรับ, จัดซื้อ, ปรึกษา ฯลฯ) |
| **ราคากลาง** | Reference price — กำหนดโดยหน่วยงานก่อนประกาศจัดซื้อ |
| **หนังสือเชิญ** | Official invitation letter |
| **บันทึกข้อความ** | Internal memo (format ราชการ) |
| **เห็นชอบ / อนุมัติ** | Endorse / Approve (formal Thai gov language) |
| **มอบหมาย** | Assign / delegate (formal) |
| **ตามนัย** | "Per the intent of..." (formal) |
| **ค่าปรับ** | Penalty (procurement contracts have strict penalty clauses) |

## 🤖 Framework-Specific

| Term | ขยายความ |
|---|---|
| **AI-PMO Layer** | Set of AI prompts/agents ที่ฝังใน framework ([R04 reference](../Research/2026-05-12_AI-PMO-Gov-Traditional-Research.md)) |
| **WWS Framework** | Witchwasin's PMO Framework — brand name of this framework (adopted v0.3.0) |
| **Rosetta Stone** | Cross-walk mapping WWS ↔ PMBOK 7 ↔ PRINCE2 ([`Rosetta-Stone.md`](Rosetta-Stone.md)) |
| **Scope-Boundary Lock** | Discipline rule (v0.3.1) — no engagement names / customer references in framework body |
| **Adoption Sequence** | Pragmatic phase order — Phase 1 → 5 → 2 → 4 → 3 (per R04 research, optimizes risk reduction) |
| **Engagement Archetype** | Generic descriptor used in place of customer name (e.g., "B2B manufacturing ERP turnaround") |

## 🧰 Methods Library (`_methods/`)

| Term | ขยายความ |
|---|---|
| **Visitor Pattern** | Meta-method · persona/posture rotation across 5 phases (Curious Learner → Co-Designer → QA Sampling → User Proxy → Coach) |
| **Stealth Discovery** | Phase 1 method · political-savvy investigation via covert intel channels (uses Curious Learner persona) |
| **Undercover Audit** | Phase 1/3/4 method · hands-on integrity check via Visitor pass cover story (uses QA Sampling persona) |
| **50 Reports Method** | Phase 1-2 method · data-driven scope trade-off using legacy report access log |
| **Walkthrough Approval** | Phase 3-4 method · formal 90-min time-boxed approval cadence (sign-off in room, not async) |
| **Time Box** | All-phase enforcement · fixed duration · variable scope (per Scrum theory + practitioner pattern) |
| **Hypercare Gap Analysis** | Phase 1/5 method · 5-dim coverage check (duration · SLA · on-site · spare parts · training refresh) |
| **Black Box Initiative** | Operating culture · eliminate single-owner bottleneck · sync-only sessions |

## 🔧 Tech Architecture (PM ↔ Tech Lead vocabulary)

> **Why this section:** PM ภาครัฐไทยมักไม่ใช่สาย tech · เวลาอ่าน TOR/proposal/vendor commit เจอศัพท์เหล่านี้ → ติด · ต้องวิ่งถาม Tech Lead · ส่วนนี้คือ "เข้าใจขอบเขตคำ" พอที่จะ
> ① คุยกับ Tech Lead ได้รู้เรื่อง ② แตก WBS ไม่ลืม component ③ ตรวจ deliverable vendor ได้ระดับโครงสร้าง
> ไม่ใช่ deep dive — สำหรับ deep dive อ่าน [Further Reading](_shared/references/tech-further-reading.md) (v1.3.0+)

### ⚙️ Component Categories (สิ่งที่ vendor มัก spec ใน BOQ/SOW)

| Term | คือ | PM ควรถามตอน... |
|---|---|---|
| **Load Balancer (LB)** | กระจาย request ระหว่าง server หลายเครื่อง · กัน 1 เครื่องตาย = ระบบล่ม | TOR บอก "concurrent user สูง" · BOQ ระบุ server ตัวเดียว → ถาม HA strategy |
| **Reverse Proxy** | ตัวกลางระหว่าง client กับ backend · ทำ SSL termination · routing · caching | spec security/SSL ที่ใด? นี่คือจุดที่ certificate อยู่ |
| **API Gateway** | Reverse proxy เฉพาะทาง API · ทำ auth · rate limit · versioning · monitoring | TOR ขอ "integrate กับ 5 ระบบรัฐ" → ถาม gateway pattern · ลด complexity |
| **CDN** (Content Delivery Network) | Cache static content ที่ edge ใกล้ user · ลด latency · ลด origin load | mobile app / web public-facing → ต้องเผื่อ CDN cost ใน BOQ |
| **Cache** (Redis · Memcached) | Memory store เก็บ hot data ลด DB query · จำเป็นกับ read-heavy system | ระบบ search · listing · ดูประวัติ → ถาม cache strategy + invalidation policy |
| **Message Queue / MQ** (Kafka · RabbitMQ · SQS) | Async pipeline · decouple producer ↔ consumer · กันงาน lost ตอน peak | TOR ระบุ batch job · notification · integration หลายระบบ → MQ ใส่ใน WBS หรือยัง? |
| **Database — RDBMS** (Oracle · PostgreSQL · MySQL · SQL Server) | Structured · ACID · join-able · เหมาะ transactional | ระบบจัดเก็บข้อมูลทางการ (financial · personnel · permit) — default choice ภาครัฐ |
| **Database — NoSQL** (MongoDB · DynamoDB · Cassandra) | Schema-flexible · scale horizontal ดีกว่า · เหมาะ log/event/document | ระบบ log/audit · IoT · session — ห้ามใช้แทน RDBMS ทุกอย่างโดยไม่ดู use case |
| **Object Storage** (S3 · Azure Blob · MinIO · GCS) | เก็บไฟล์ · เอกสาร · image · backup · ราคาถูกกว่า disk attached | TOR ขอเก็บเอกสาร 5 ปี · scan PDF → object storage ไม่ใช่ DB blob |
| **Container** (Docker) | Package app + dependencies เป็น image · ติดตั้งทุก env เหมือนกัน | Vendor บอก "deploy on Kubernetes" → ต้อง container-ready · มี image registry หรือยัง? |
| **Orchestrator** (Kubernetes / K8s) | บริหาร container หลายตัว · auto-restart · scale · rolling update | สเปคใหญ่ + HA + multi-region → K8s reasonable · เล็ก/ง่าย → over-engineering |

### 🏗️ Architecture Patterns (เวลา vendor เสนอ proposal)

| Term | คือ | PM ควรถามตอน... |
|---|---|---|
| **Monolith** | Codebase เดียว · deploy ทั้งก้อน · เริ่มเร็ว · scale ยากเมื่อโต | proposal ภาครัฐทั่วไป — default · ถาม "ถ้าโต X เท่าใน 3 ปี · path ยังไง?" |
| **Microservices** | แยกเป็น service เล็กๆ · deploy แยก · scale แยก · ซับซ้อนกว่าใน ops | Vendor เสนอ microservices ระบบ <100 user → over-engineering · ถาม justification |
| **3-tier (Presentation / App / Data)** | classic pattern · web + app server + DB · ใช้บ่อยภาครัฐ | spec architecture diagram ของ vendor ตรงนี้หรือเปล่า? |
| **Event-driven / Pub-Sub** | Component คุยผ่าน event ไม่ direct call · loose coupling | ระบบ notification · audit log · workflow → pattern นี้เหมาะ |
| **Serverless / FaaS** (Lambda · Functions) | รัน code โดยไม่ดูแล server · จ่ายตาม invocation | งาน sporadic + low traffic · cost-effective · แต่ vendor lock-in สูง |
| **ETL / ELT** | Extract-Transform-Load · ย้ายข้อมูล raw → warehouse | TOR มี data migration / reporting / BI → ETL pipeline ต้องอยู่ใน WBS |
| **Headless / API-first** | Backend แยก frontend · frontend หลายช่อง (web · mobile · partner) | TOR ขอทั้ง web + mobile + API ภายนอก → headless ลดงาน duplicate |

### 📊 Quality Attributes (สิ่งที่ Tech Lead พูดถึงแล้ว PM ต้องเข้าใจ)

| Term | คือ | PM ควรถามตอน... |
|---|---|---|
| **Scalability** | ระบบรับ load มากขึ้นได้โดยไม่พัง · vertical (server ใหญ่ขึ้น) vs horizontal (server หลายเครื่อง) | TOR บอก "1M user" · "Nationwide rollout" → scale plan ใน design ที่ใด? |
| **Latency** | เวลาตอบสนอง 1 request — milliseconds | SLA spec "response time < 2s" → latency vs throughput ต่างกัน |
| **Throughput** | จำนวน request ต่อหน่วยเวลา — req/sec | TOR "รองรับ 10K transaction/นาที" = throughput · ไม่ใช่ latency |
| **Availability** | สัดส่วน uptime — เช่น 99.9% (= down 8.7 ชม./ปี) · 99.99% (= down 52 นาที/ปี) | SLA ขอ 99.9% เทียบกับ 99.99% — cost ต่างกันมาก · justify ใน proposal |
| **Consistency** | ทุก replica เห็นข้อมูลเดียวกัน · trade-off กับ availability (CAP theorem) | ระบบ financial → strong consistency · ระบบ feed → eventual OK |
| **CAP Theorem** | Distributed system ได้แค่ 2 จาก 3: Consistency · Availability · Partition tolerance | Vendor เสนอ multi-region · "highly available + strongly consistent" → ระวัง สื่อสารผิด |
| **ACID** | Atomicity · Consistency · Isolation · Durability — DB transaction guarantee | ระบบเงิน · ตรวจรับ · invoice — ต้อง ACID · ห้ามใช้ eventual consistency |
| **SLA / SLO / SLI** | SLA = สัญญากับลูกค้า · SLO = target ภายใน · SLI = actual measurement | TOR ระบุ SLA · vendor commit อะไรเป็น SLO/SLI ที่ตรวจสอบได้? |
| **HA** (High Availability) | ไม่มี single point of failure · auto-failover · redundant component | Mission-critical → HA architecture · จด redundancy point ใน BOQ |
| **DR** (Disaster Recovery) | แผนกู้คืนกรณี region/site ล่ม · มี RPO (data loss tolerance) + RTO (downtime tolerance) | TOR ภาครัฐมัก require DR site · RPO/RTO spec ที่ใด? |

### 🔧 Operations & Delivery (สิ่งที่มัก "ลืมใส่ WBS")

| Term | คือ | PM ควรถามตอน... |
|---|---|---|
| **CI/CD** (Continuous Integration / Continuous Deployment) | Pipeline test + build + deploy อัตโนมัติ ทุก commit | proposal กล่าวถึงเลยไหม? · CI/CD = effort vendor + setup cost — มัก hidden |
| **IaC** (Infrastructure as Code · Terraform · CloudFormation) | กำหนด infra ผ่าน code · reproducible · version-controlled | vendor manual provision = risk · IaC = audit-friendly + reproducible DR |
| **Observability** | Logs · Metrics · Traces — 3 pillars ที่ทำให้รู้ระบบเกิดอะไร | Phase 5 Hypercare ต้องมี — vendor commit ไหม? ใครเฝ้า dashboard? |
| **Monitoring** | Subset ของ observability · alert เมื่อ metric แตะ threshold | Production-ready criterion · ห้าม go-live โดยไม่มี alert active |
| **APM** (Application Performance Monitoring · Datadog · New Relic · Dynatrace) | Tool ตรวจ latency · error rate · throughput level app | TOR ภาครัฐขนาดใหญ่ควรมี APM line ใน BOQ — ไม่งั้น blind ตอน prod |
| **Backup / Snapshot** | Copy ข้อมูล + system state ไว้กู้คืน · frequency · retention | TOR ระบุ backup policy ที่ใด? ตรงกับ RPO/DR หรือเปล่า? |
| **Rate Limiting** | จำกัด request/user ต่อหน่วยเวลา · กัน abuse + overload | TOR ขอ public API → rate limit policy ที่ใด? |
| **Auth — OAuth 2.0 / OIDC / SAML / JWT** | Standard protocols สำหรับ login/SSO/authorization | TOR ขอ SSO รัฐ (ThaID · DGA Connect) → spec protocol ที่ใด? |
| **mTLS** (mutual TLS) | Client + Server verify cert ซึ่งกันและกัน · ใช้ system-to-system | Integration ภาครัฐระหว่างหน่วย → ความปลอดภัยระดับนี้พอ? |
| **Zero-Trust** | สมมุติ network ไม่ปลอดภัย · verify ทุก request · เปลี่ยน paradigm จาก perimeter-based | Modernization brief · cloud migration → คุยกับ Tech Lead ว่าใช้ pattern นี้ไหม |

### 💡 PM Survival Tips (Architecture-aware)

1. **อย่ากลัวศัพท์ Tech** — ส่วนใหญ่ map ได้กับ business concept (Cache = "ตู้กดน้ำใกล้โต๊ะ ไม่ต้องเดินไปครัวทุกครั้ง")
2. **ถาม "Why this choice" เสมอ** — vendor เสนอ pattern A ก็ถาม "ทำไมไม่ B?" — ถ้าตอบไม่ได้ = red flag
3. **ใส่ตามนี้ใน WBS:** auth + cache + queue + observability + CI/CD + backup + DR · มัก hidden แต่ effort สูง
4. **3 คำควรเช็คใน vendor proposal:** "Production-ready criteria" · "RPO/RTO" · "Observability/SLO" — ครบทั้ง 3 = vendor มี maturity
5. **Patterns ที่ครอบทุกครั้ง:** Thai gov ใหญ่กว่า "monolith + 3-tier + active-passive DR" rare · เล็กกว่านี้ก็แปลก · vendor พูด microservices/K8s → ขอ justify

> 📚 **Attribution:** Tech concepts adapted from [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) (CC BY 4.0) · filtered through Thai gov procurement reality. Other tech references: see [`_shared/references/tech-further-reading.md`](_shared/references/tech-further-reading.md)

---

## 👥 Roles & Personas

> **Why this section (since v1.3.1):** Thai gov RFP มัก spec roles แต่ละบทบาทแยกใน vendor manpower table — แต่ภาษาไทยมัก conflate (เช่น "SA" ใน RFP บางที่ครอบ BA + Architect + TL). Section นี้ disambiguate · ระบุ "ใครรับผิดชอบอะไร" ใน framework + map กลับไป RFP terms
>
> **v1.3.1 partial · v1.4.0 = full RACI table + new SA sub-tasks** (per D-PCC08)

### 🎯 Core Project Roles

| Role | ภาษาไทยใน RFP/Proposal | What they own (per WWS) | Conflate warning |
|---|---|---|---|
| **PM** (Project Manager) | ผู้จัดการโครงการ · PM | Schedule · scope · budget · stakeholder coordination · risk · phase exit gates · WBS authoring (with SA tech review since v1.4.0) | บางที่ใช้ "PM" รวม Vendor PM + Customer PM — ระบุชัด in stakeholder map (Phase 1.1.6) |
| **BA** (Business Analyst) | นักวิเคราะห์ธุรกิจ · นักวิเคราะห์ความต้องการ | Business requirement gathering · use case · workflow as-is/to-be · ผู้ใช้ interview · acceptance criteria | งานเล็ก: BA = SA = one person · งานใหญ่: แยก · ใน TOR Thai gov มัก spec แยก |
| **SA** (System Analyst) | นักวิเคราะห์ระบบ · System Analyst · SA | Tech requirement translation · system design outline · ADR · integration spec · data model · TOR tech compliance · FSD tech section authoring | ⚠️ มัก conflate กับ BA · กับ Solution Architect · กับ Tech Lead — ใน Thai gov RFP "SA" มักรวม Architect-light + spec writer |
| **Solution Architect** (Sol Arch) | สถาปนิกระบบ · Solution Architect | High-level architecture · multi-system integration · technology selection · cross-system standards · senior SA role | RFP ขนาดใหญ่ (>50M THB) มัก spec แยกจาก SA · งานเล็ก = SA ทำเอง |
| **Tech Lead** (TL) | หัวหน้าทีมพัฒนา · Technical Lead · Dev Lead | Dev team line management · code architecture · sprint planning · developer mentoring · code review standards · build/deploy strategy | ⚠️ ในงานเล็กมัก conflate กับ SA · WWS แยกชัด: SA = design phase · TL = build phase |
| **Vendor PM** | PM ฝั่งผู้รับจ้าง | Vendor-side delivery · sub-contractor · customer interface from vendor side | ต้องระบุ vs Customer PM ตอน stakeholder map |
| **Customer (Owner)** | เจ้าของระบบ · ผู้ว่าจ้าง · หน่วยงาน A | Final acceptance · payment authority · scope change approval · executive sponsor | บางที = หลายระดับ: หน่วยงาน user vs หน่วยงาน purchasing |

### 📊 RACI Table per Phase (v1.4.0+)

> **Legend:** R = Responsible (does work) · A = Accountable (owns outcome · 1 only) · C = Consulted (provides input) · I = Informed (kept aware) · blank = not involved
> **Granularity:** Phase × sub-task level · per-role · for tech-aware engagement
> **Source:** Per-sub-task README owner fields (consolidated · v1.4.0)

#### Phase 1 — Pre-Project & TOR Decoding

| Sub-task | PM | BA | SA | Sol Arch | Tech Lead | Customer |
|---|---|---|---|---|---|---|
| 1.1.1-1.1.4 RAW intake · section · tokenization · ambiguity | A/R | C | C | | | I |
| 1.1.5 Glossary Extraction | A | R | C | | | I |
| **1.1.5.5 Tech Assumption** 🆕 v1.4.0 | A (facilitator) | C | **R** | C | C | I |
| 1.1.6 Stakeholder Map | A/R | C | | | | C |
| 1.1.7 Clarification Drafting | A/R | C | C | | C | C (review) |
| 1.1.8 Briefing Pack | A/R | C | C | | C | I |
| **1.1.9 Tech Scale Scan** 🆕 v1.3.0 (optional) | A (facilitator) | | **R** (since v1.3.1) | C | C | I |
| 1.2 RTM | A | R | C | | C | I |
| 1.3 Compliance Checklist | A | R | C | | | C |
| 1.4 Boundary Matrix | A/R | | C | | C | C |

#### Phase 2 — Master Planning

| Sub-task | PM | BA | SA | Sol Arch | Tech Lead | Customer |
|---|---|---|---|---|---|---|
| 2.1.1-2.1.7 WBS · activity · dependency · duration · resource · CPM · milestone | A/R | C | C | | C | I |
| **2.1.7.5 WBS Tech Review** 🆕 v1.4.0 | A (facilitator) | | **R/A on tech** | C | C | I |
| 2.1.8 Baseline Sign-off | A/R | | C | | C | C (sign) |
| 2.2.1 FSD Outline | A | C | R | | C | I |
| 2.2.2 Functional Section | A | R | C | | C | I |
| 2.2.3 Non-Functional Spec | A | C | C | C | R | I |
| 2.2.4 Integration Spec | A | C | R | C | C | I |
| 2.2.5 Data Spec | A | C | R | | C | I |
| 2.2.6 SOW Deliverable List | A/R | C | C | | C | C |
| 2.2.7 Acceptance Criteria | A | R | C | | C | C |
| 2.2.8 Review Cycle | A/R | C | C | | C | R (review) |
| **2.2.8.5 System Design + ADR** 🆕 v1.4.0 | A (facilitator) | | **R/A** | C | R (joint review) | I |
| 2.3 Resource Plan | A/R | | C | | C | I |

#### Phase 3 — Execution & Unblocking

| Sub-task | PM | BA | SA | Sol Arch | Tech Lead | Customer |
|---|---|---|---|---|---|---|
| 3.1.1 Workstream Definition | A/R | | C | | C | I |
| **3.1.1.5 Detailed Design Review** 🆕 v1.4.0 | A (facilitator) | | **R/A** | C | **R/A** (joint with SA) | I |
| 3.1.2 Integration Point Mapping | A | | C | | R | I |
| 3.1.3 Dev Cadence | A/R | | | | C | I |
| 3.1.4-3.1.8 Build phase | A | C | C | | R/A | I (mid-build review = C) |
| 3.2 Walkthrough Approval | A/R | C | C | | C | R (approval) |
| 3.3 Hardware Site Audit | A/R | | C | | C | C |

#### Phase 4 — UAT & Go-Live

| Sub-task | PM | BA | SA | Sol Arch | Tech Lead | Customer |
|---|---|---|---|---|---|---|
| 4.1 Master Data Migration | A/R | C | R | | C | C (sign migration) |
| 4.2 Security PenTest Sign-off | A | | C | | C | C (commit fix) |
| 4.3 UAT Script + RTM | A/R | R | C | | C | R (run UAT) |

#### Phase 5 — Closure & Hypercare

| Sub-task | PM | BA | SA | Sol Arch | Tech Lead | Customer |
|---|---|---|---|---|---|---|
| 5.1 Hypercare Gap Analysis | A/R | | C | | C | C |
| 5.2 Lessons Learned AI KB | A/R | C | C | | C | C |

### 🔀 Disambiguation Rules (Thai gov reality)

**Rule 1 — "SA" ใน TOR/RFP**

ตรวจสามจุดเสมอ:
1. **Manpower table** ใน proposal — line "นักวิเคราะห์ระบบ" · มีกี่คน · year-experience requirement · CV-attached?
2. **Activity table** — กิจกรรมที่ SA รับผิดชอบ (เช่น "เขียน FSD", "ออกแบบโครงสร้างฐานข้อมูล", "เขียน ADR")
3. **Phase mapping** — SA join Phase ไหนบ้าง?

ถ้า 3 จุดนี้ไม่ตรง = vendor proposal มี ambiguity · raise clarification ใน 1.1.7

**Rule 2 — SA vs BA confusion**

| Indicator | SA work | BA work |
|---|---|---|
| Output | System design · ER diagram · API contract | Use case · process flow as-is/to-be · interview note |
| Audience | Developer + ตรวจรับ tech | User + Business stakeholder |
| Language | Technical (component · interface · constraint) | Business (workflow · permission · approval flow) |
| When | After requirement stable | During requirement gathering |

**Rule 3 — SA vs Tech Lead**

- **SA = "what to build · why this design"** (Phase 1-2 ownership · sub-tasks 1.1.5.5 · 2.1.7.5 · 2.2.8.5)
- **TL = "how to build · who builds it"** (Phase 3 ownership · 3.1.4-3.1.8)
- **3.1.1.5 = SA + TL joint** (handoff boundary · transition Phase 2→3)
- ใน WWS v1.4.0+ formalized ผ่าน 4 SA sub-tasks + 10th method "Tech Lead Interface"

---

## 🤖 AI Augmentation Vocab

| Term | ขยายความ |
|---|---|
| **JSON Schema (Draft 2020-12)** | Standard used in [`_shared/prompts/schemas/`](_shared/prompts/schemas/) to validate prompt output |
| **Eval Harness** | Regression test framework in [`_shared/eval/`](_shared/eval/) — runs prompts via LLM, validates output, diffs vs expected |
| **Provider Adapter** | Plug-in LLM backend (Anthropic / OpenAI / Ollama) for eval harness — provider-agnostic design |
| **Fixture** | Synthetic input data for prompt testing (lives in `_shared/eval/fixtures/`) |
| **Golden Output** | Known-good expected output per fixture (lives in `_shared/eval/expected/`) |
| **Smoke Test** | Fast structural check of schemas + fixtures (no LLM call) — `runner.py --smoke` |
| **Bid-Response 3-Layer** | TOR document pattern in Thai e-bidding: `tor-clause` / `bidder-acknowledgement` / `bidder-response` (detected via "บริษัทฯ รับทราบ" markers) |
| **2-Tier Stakeholder** | Governance pattern (v0.2.2) — funding tier (กองทุน, oversight only) vs operational tier (direct management) |
| **Intake × Execution Mode Matrix** | Phase 1 entry declaration (v0.2.2) — 4 profiles: live+bid / live+audit / historical+audit / historical+learning |

---

> ⏳ เพิ่ม term ใหม่ — append ไปท้ายตารางในหมวดที่เหมาะ
