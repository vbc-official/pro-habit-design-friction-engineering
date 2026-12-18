# Building Sticky Habits via Cue Design and Friction Engineering (Xây dựng thói quen bền vững qua thiết kế tín hiệu và điều chỉnh ma sát)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-habit-design-friction-engineering` | **License:** MIT

- **EN:** Applies behavioral science (cue-craving-response-reward and friction engineering) to build durable positive habits and systematically dismantle unwanted behaviors.
- **VI:** **Xây dựng thói quen bền vững qua thiết kế tín hiệu và điều chỉnh ma sát** - Ứng dụng khoa học hành vi với vòng lặp tín hiệu-khao khát-phản hồi-phần thưởng và kỹ thuật điều chỉnh ma sát để hình thành thói quen tốt và loại bỏ thói quen xấu.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Building Sticky Habits via Cue Design and Friction Engineering** (**Xây dựng thói quen bền vững qua thiết kế tín hiệu và điều chỉnh ma sát**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Starting a daily habit (exercise, writing, coding, reading, meditation) that has repeatedly failed on willpower alone.
- Breaking a sticky bad habit (late-night scrolling, snacking, procrastination) by modifying the environment.
- Designing a morning or evening routine using habit stacking.
- Recovering consistency after travel, illness, or a missed streak.

**Sample Prompts (EN / VI):**
- *"Use `pro-habit-design-friction-engineering` to execute Building Sticky Habits via Cue Design and Friction Engineering for my current project."*
- *"Áp dụng skill `pro-habit-design-friction-engineering` (Xây dựng thói quen bền vững qua thiết kế tín hiệu và điều chỉnh ma sát) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Building Sticky Habits via Cue Design and Friction Engineering."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Environment Beats Willpower: Design your physical and digital spaces so good habits are the path of least resistance.
- Two-Minute Entry Scaling: Scale any new habit down to a 2-minute gateway version until the identity and cue are automatic.
- Habit Stacking: Anchor a new behavior immediately after an existing automatic daily habit.
- Never Miss Twice: Missing one day is normal variance; missing two consecutive days starts a new competing habit.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Habits (Build or Break)** | 1-2 habits to build and/or 1-2 unwanted habits to reduce or eliminate. |
| **Current Daily Anchors** | Reliable existing routines (waking up, making coffee, closing laptop, brushing teeth). |
| **Environment & Failure Triggers** | Where and when the habit happens, plus what usually derails consistency. |
| **Minimum Viable Time** | Realistic daily time available even on chaotic days. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Habits (Build or Break)": "<1-2 habits to build and/or 1-2 unwanted habits t>",
  "Current Daily Anchors": "<Reliable existing routines (waking up, making co>",
  "Environment & Failure Triggers": "<Where and when the habit happens, plus what usua>",
  "Minimum Viable Time": "<Realistic daily time available even on chaotic d>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Diagnose the Habit Loop (Cue-Routine-Reward)
  - For each target habit, identify the exact trigger (time, location, emotional state) and underlying reward.
  - Limit active habit changes to 1-2 at a time to prevent cognitive overload.

### Step 2: Write Implementation Intentions & Habit Stacks
  - Define exact specs: 'I will [BEHAVIOR] at [TIME] in [LOCATION]'.
  - Attach each new habit to a rock-solid anchor: 'After I [CURRENT HABIT], I will [NEW HABIT]'.

### Step 3: Engineer Friction (20-Second Rule)
  - For good habits, reduce activation friction to <20 seconds (e.g., lay out gym clothes, open IDE/doc the night before).
  - For bad habits, add >=20 seconds or 3+ steps of friction (e.g., log out of apps, move phone charger out of the bedroom).

### Step 4: Design Minimum Viable Days & Reward
  - Define a 2-minute 'Bad Day Version' (e.g., 1 pushup, 50 words, 1 page) so the chain stays alive under stress.
  - Pair the habit with an immediate, healthy micro-reward or visual tracker.

### Step 5: Install the Never-Miss-Twice Recovery Protocol
  - Define a pre-committed recovery rule for missed days so guilt never spirals into abandonment.
  - Review habit friction points every Sunday and adjust cues if adherence drops below 80%.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Four Laws of Behavior Change: Make it Obvious, Attractive, Easy, and Satisfying (invert all four to break bad habits).
- 2-Minute Gateway Rule: Master showing up for 2 minutes every day before optimizing duration or intensity.
- Never Miss Twice Rule: If Day N is missed, Day N+1's only requirement is the 2-minute minimum version.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Attempting to overhaul 6 habits simultaneously on January 1st.
- [!] Relying on vague motivation ('I want to read more') without a specific time, place, and physical cue.
- [!] Increasing difficulty too fast in Week 2 before the cue-response loop is automatic.
- [!] Keeping friction-free distractions (phone on desk, TV logged in) within arm's reach.

### Verification Checklist
- [ ] Habit Design Blueprint specifying Cue, Stack, 2-Minute Version, and Full Version.
- [ ] Physical and digital Friction Engineering checklist.
- [ ] 30-day visual habit tracker with Never-Miss-Twice recovery protocol.
- [ ] Troubleshooting guide for travel and high-stress weeks.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-habit-design-friction-engineering.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-habit-design-friction-engineering` (Windows) or `~/.gemini/config/plugins/pro-habit-design-friction-engineering` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-habit-design-friction-engineering/` into `.agents/skills/pro-habit-design-friction-engineering` or `.claude/skills/pro-habit-design-friction-engineering`.

### Repository Layout / Cấu trúc tệp
```text
pro-habit-design-friction-engineering/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-habit-design-friction-engineering/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
