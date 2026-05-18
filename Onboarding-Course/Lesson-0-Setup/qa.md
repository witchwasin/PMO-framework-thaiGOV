<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Witchwasin -->

# Lesson 0 · Common Stuck Points

---

## Q: "`claude --version` ไม่เจอ command / command not found"

**A:** Claude Code ยังไม่ install หรือ install แล้วแต่ PATH ไม่มี

1. ดาวน์โหลด install จาก: https://claude.com/claude-code (Mac · Windows · Linux)
2. หลัง install · **restart terminal** (PATH update เกิดหลัง restart shell)
3. Re-test: `claude --version`

ถ้ายังไม่เจอ:
- Mac (zsh): `echo $PATH` · check `/usr/local/bin` หรือ `~/.local/bin` อยู่ใน PATH
- Re-run installer

---

## Q: "Workspace folder ไม่มี · ผมเป็น invited user · clone ยังไง?"

**A:** Workspace `witchwasin/witchwasin` เป็น **private repo** · ต้องมี access ก่อน

1. ขอ owner (witchwasin@gmail.com) invite GitHub account ของคุณเข้า repo
2. หลัง accept invitation · clone:
   ```bash
   gh repo clone witchwasin/witchwasin ~/Documents/GitHub/witchwasin
   ```
3. หรือถ้าใช้ HTTPS:
   ```bash
   git clone https://github.com/witchwasin/witchwasin.git ~/Documents/GitHub/witchwasin
   ```

ถ้า `gh` not installed:
- Mac: `brew install gh` แล้ว `gh auth login`

---

## Q: "`/start-onboarding` บอก 'command not found' หรือ Claude ไม่รู้จัก skill"

**A:** Skill ไฟล์ไม่มีในเครื่อง · 4 ขั้นตอน:

1. **Check skill + command exist:**
   ```bash
   # /start-onboarding เป็น command ที่ route ไปยัง skill wws-course-runner
   ls ~/Documents/GitHub/witchwasin/.claude/commands/start-onboarding.md
   ls ~/Documents/GitHub/witchwasin/.claude/skills/wws-course-runner/SKILL.md
   ```
   ควรเห็นทั้ง 2 ไฟล์

2. **ถ้าไฟล์ใดไฟล์หนึ่งหาย · pull latest:**
   ```bash
   cd ~/Documents/GitHub/witchwasin/
   git pull origin main
   ```

3. **Restart Claude Code:**
   ```bash
   # exit ก่อน
   exit
   # เปิดใหม่
   cd ~/Documents/GitHub/witchwasin/
   claude
   ```

4. **ลอง list skills available:**
   ```
   /
   ```
   (พิมพ์ `/` แล้วรอ autocomplete · ควรเห็น `start-onboarding` ใน list)

ยังไม่ work → email witchwasin@gmail.com subject "Lesson 0 skill stuck"

---

## Q: "Claude บอก 'file not found' ตอนอ่าน `../_case-study/...`"

**A:** Working directory ผิด · Claude Code ใช้ relative path จาก cwd ตอน launch

ตรวจ cwd:
```
ผมอยู่ folder ไหน · ใช้ pwd
```

ควรเห็น path ลงท้ายด้วย `02-WWSFramework/Onboarding-Course/Lesson-0-Setup` หรือลึกกว่า

**ถ้าผิด · exit Claude Code · cd · เปิดใหม่:**
```bash
exit
cd ~/Documents/GitHub/witchwasin/02-WWSFramework/Onboarding-Course/Lesson-0-Setup
claude
```

**ทำไม cwd สำคัญ?** ทุก Lesson README ใช้ relative path `../_case-study/...` · path นี้ resolve ถูกต้องก็ต่อเมื่อ cwd อยู่ใน Lesson folder

---

## Q: "Claude Code version เก่า · upgrade ยังไง?"

**A:** Claude Code มี auto-update ปกติ · ถ้าไม่:

- Mac (installer): re-download installer · run · เลือก "Upgrade existing"
- หรือ `claude --version` → ดู release ล่าสุดที่ https://claude.com/claude-code/changelog

WWS Framework v1.2.4+ ต้องการ Claude Code อย่างน้อย version ที่ support **Skills system** (Q1 2026+)

---

## Q: "ผมยังไม่แน่ใจว่า course นี้คุ้มเริ่มไหม"

**A:** 3 คำถาม self-check:

1. **คุณกำลังจะรับ Thai gov IT engagement ใน 3 เดือนข้างหน้าไหม?**
   - ใช่ → course นี้คุ้มแน่นอน (saved 20+ hr learning curve)
   - ไม่ → reference reading (`../README.md` + `GUIDEBOOK.md`) อาจพอ

2. **คุณมีเวลา 2-3 hr ติดต่อกัน (หรือแบ่ง 5 sessions)?**
   - ใช่ → start
   - ไม่ → defer · เก็บไว้ตอนมี TOR จริงในมือ (จะ stick มากกว่า)

3. **คุณ comfortable กับ markdown + command-line basic?**
   - ใช่ → course flow ราบรื่น
   - ไม่ → ลอง read `../README.md` 30 นาที ก่อน · ถ้าตามได้ค่อย start course

---

## Q: "Mac vs Windows · มีอะไรต่างไหม?"

**A:** Course ทำงานบนทั้งสอง · แต่ command syntax ต่าง:

| Action | Mac/Linux | Windows |
|---|---|---|
| List files | `ls` | `dir` (cmd) หรือ `ls` (PowerShell + Git Bash) |
| Change dir | `cd ~/Documents/...` | `cd %USERPROFILE%\Documents\...` (cmd) |
| Restart shell | exit terminal · open new | exit · open new |

**คำแนะนำสำหรับ Windows:** ใช้ **WSL2** + Ubuntu สำหรับ uniform experience · ลด syntax friction

---

## ยังติด?

```
/start-onboarding stuck <ปัญหา>
```

หรือ email feedback: `witchwasin@gmail.com` (subject: "Lesson 0 stuck")
