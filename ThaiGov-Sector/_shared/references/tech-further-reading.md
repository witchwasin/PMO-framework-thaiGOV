# Tech Further Reading — สำหรับ PM ภาครัฐที่อยาก deep dive

> **Purpose:** หลังจากอ่าน [`GLOSSARY.md` § Tech Architecture](../../GLOSSARY.md#-tech-architecture-pm--tech-lead-vocabulary) แล้วยังอยากเข้าใจลึกขึ้น
> **Audience:** PM ที่ทำงานภาครัฐไทย · ไม่ใช่สาย tech · ต้อง self-study เพื่อคุยกับ Tech Lead รู้เรื่อง
> **Approach:** Link-out only · WWS ไม่ reproduce content จาก external source (license + maintenance + voice consistency)

---

## 🌟 Recommended Reading Order

### 1️⃣ Foundational — เข้าใจคำศัพท์ + concept หลัก

**[system-design-primer](https://github.com/donnemartin/system-design-primer)** by Donne Martin
- ⭐ 350k+ stars · CC BY 4.0
- ครอบ topic: Scalability · Load Balancer · Caching · DB · Async · Communication · Security
- **PM อ่านส่วนไหน?**
  - [Index of system design topics](https://github.com/donnemartin/system-design-primer#index-of-system-design-topics) — vocab map
  - [Performance vs scalability](https://github.com/donnemartin/system-design-primer#performance-vs-scalability) — เข้าใจคำต่างกัน
  - [Availability vs consistency](https://github.com/donnemartin/system-design-primer#availability-vs-consistency) — CAP theorem applied
  - [Cache](https://github.com/donnemartin/system-design-primer#cache) + [Asynchronism](https://github.com/donnemartin/system-design-primer#asynchronism) — ส่วนที่ PM มัก "ลืมใส่ WBS"
- **ข้าม section ไหน:** "Object-oriented design interview questions" (สำหรับ engineer) · "Design pastebin" และ specific system design problems (ภาษา technical · ไม่เกี่ยวบทบาท PM)
- **เวลา:** ~3-4 ชม. skim · ~1 สัปดาห์ deep
- **ทำไม WWS แนะนำตัวนี้:** WWS GLOSSARY tech section adapt มาจากแหล่งนี้ — terminology align กัน

### 2️⃣ Visual — สำหรับ convince stakeholder/ลูกค้า

**[system-design-101](https://github.com/ByteByteGoHq/system-design-101)** by ByteByteGo
- ⭐ 80k+ stars · ⚠️ **CC BY-NC-ND 4.0** (ห้าม adapt + ห้าม commercial reuse)
- จุดเด่น: 100+ visual diagrams สรุป concept ที่ซับซ้อน
- **PM ใช้ยังไง:**
  - เปิด link ในมือถือ · พกไปประชุม · ใช้เป็น **"reference picture"** เวลาคุยกับลูกค้า
  - คอนเซปต์ที่ visual ช่วยอธิบายดี: REST vs GraphQL · Microservices vs Monolith · Cache strategies · MQ pattern (Kafka vs RabbitMQ) · DB replication · CDN
- **⚠️ ห้าม:**
  - ❌ Copy diagram ลง slide WWS / pitch deck (license ห้าม derivative + commercial)
  - ❌ Embed image ใน deliverable customer
  - ✅ Link ให้คนเปิดดูเอง = OK

### 3️⃣ Checklist — สำหรับเช็ค WBS infrastructure

**[developer-roadmap — Software Architect](https://roadmap.sh/software-architect)** by Kamran Ahmed
- ⭐ 350k+ stars · ⚠️ **All rights reserved** (proprietary · personal use only)
- จุดเด่น: Visual roadmap แบ่ง topic เป็น node — เห็นภาพรวม "tech architect ต้องรู้อะไรบ้าง"
- **PM ใช้ยังไง:**
  - เปิด roadmap แล้วใช้เป็น **mental checklist** เวลาแตก WBS — "node ไหนที่ vendor proposal ยังไม่พูดถึง?"
  - Topic ที่ PM ภาครัฐมักลืม (ตาม roadmap): Caching · Messaging · CI/CD · Observability · Security strategies · Architectural patterns
- **⚠️ ห้าม:**
  - ❌ Copy/screenshot roadmap content (license: personal use only · ห้าม publish/share content นอก repo)
  - ❌ Reproduce node list ใน WWS deliverable
  - ✅ Link ออกไปเท่านั้น

---

## 📚 อื่นๆ (รายชื่อ supplementary · ไม่ verify ทั้งหมด)

- **[12 Factor App](https://12factor.net/)** — methodology สำหรับ cloud-native app · ทุก factor PM ควรเช็คใน vendor proposal
- **[CNCF Landscape](https://landscape.cncf.io/)** — visual map ของ cloud-native ecosystem · ดูว่า vendor เลือก stack เหมาะกับ TOR scale หรือเปล่า
- **[Martin Fowler's blog](https://martinfowler.com/architecture/)** — short essays · "ทำไมเลือก pattern A vs B" — เหมาะเมื่อ vendor justify ไม่ได้
- **[NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)** — สำหรับ security section ของ TOR · ภาครัฐ Thai มัก reference

---

## 🎯 Reading-to-Action Map

| ติดตอน... | เปิดที่... |
|---|---|
| TOR เขียน "1M concurrent user" — ต้องเผื่ออะไร? | primer § Performance · Scalability |
| Vendor เสนอ "microservices on K8s" — เหมาะกับ scale จริงไหม? | roadmap.sh node "Application Architecture" + Martin Fowler |
| ลูกค้าถาม "CDN จำเป็นไหม?" | system-design-101 visual on CDN (เปิด link ในประชุม) |
| Evidence Pack ขอ "DR plan" — ตรวจอะไร? | primer § Availability + 12 Factor |
| Vendor เสนอ "highly available + strongly consistent" | primer § CAP Theorem |
| Phase 5 Hypercare — observability ครบไหม? | roadmap.sh node "Operations" |
| Cloud migration — เริ่มอย่างไร? | 12 Factor + CNCF Landscape |

---

## 📜 Attribution & License

| Source | License | WWS use |
|---|---|---|
| [system-design-primer](https://github.com/donnemartin/system-design-primer) | CC BY 4.0 | Adapted into GLOSSARY tech section · NOTICE file credits |
| [system-design-101](https://github.com/ByteByteGoHq/system-design-101) | CC BY-NC-ND 4.0 | Link-out only · no derivative |
| [developer-roadmap](https://github.com/kamranahmedse/developer-roadmap) | All rights reserved | Link-out only · no content reuse |

> **Found broken link or stale content?** เปิด issue ที่ WWS repo · maintainer จะ verify + อัปเดต

---

> 🛡️ **Maintenance note:** External links may become stale. Verification cadence = quarterly. Last verified: 2026-05-18.
