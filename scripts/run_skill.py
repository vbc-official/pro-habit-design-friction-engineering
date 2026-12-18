#!/usr/bin/env python3
"""Python runner and input validator for pro-habit-design-friction-engineering."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "486",
  "slug": "pro-habit-design-friction-engineering",
  "title": "Building Sticky Habits via Cue Design and Friction Engineering",
  "description": "Applies behavioral science (cue-craving-response-reward and friction engineering) to build durable positive habits and systematically dismantle unwanted behaviors.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Habits (Build or Break)",
      "detail": "1-2 habits to build and/or 1-2 unwanted habits to reduce or eliminate."
    },
    {
      "field": "Current Daily Anchors",
      "detail": "Reliable existing routines (waking up, making coffee, closing laptop, brushing teeth)."
    },
    {
      "field": "Environment & Failure Triggers",
      "detail": "Where and when the habit happens, plus what usually derails consistency."
    },
    {
      "field": "Minimum Viable Time",
      "detail": "Realistic daily time available even on chaotic days."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Diagnose the Habit Loop (Cue-Routine-Reward)",
      "actions": [
        "For each target habit, identify the exact trigger (time, location, emotional state) and underlying reward.",
        "Limit active habit changes to 1-2 at a time to prevent cognitive overload."
      ]
    },
    {
      "stepTitle": "Write Implementation Intentions & Habit Stacks",
      "actions": [
        "Define exact specs: 'I will [BEHAVIOR] at [TIME] in [LOCATION]'.",
        "Attach each new habit to a rock-solid anchor: 'After I [CURRENT HABIT], I will [NEW HABIT]'."
      ]
    },
    {
      "stepTitle": "Engineer Friction (20-Second Rule)",
      "actions": [
        "For good habits, reduce activation friction to <20 seconds (e.g., lay out gym clothes, open IDE/doc the night before).",
        "For bad habits, add >=20 seconds or 3+ steps of friction (e.g., log out of apps, move phone charger out of the bedroom)."
      ]
    },
    {
      "stepTitle": "Design Minimum Viable Days & Reward",
      "actions": [
        "Define a 2-minute 'Bad Day Version' (e.g., 1 pushup, 50 words, 1 page) so the chain stays alive under stress.",
        "Pair the habit with an immediate, healthy micro-reward or visual tracker."
      ]
    },
    {
      "stepTitle": "Install the Never-Miss-Twice Recovery Protocol",
      "actions": [
        "Define a pre-committed recovery rule for missed days so guilt never spirals into abandonment.",
        "Review habit friction points every Sunday and adjust cues if adherence drops below 80%."
      ]
    }
  ],
  "rules": [
    "Four Laws of Behavior Change: Make it Obvious, Attractive, Easy, and Satisfying (invert all four to break bad habits).",
    "2-Minute Gateway Rule: Master showing up for 2 minutes every day before optimizing duration or intensity.",
    "Never Miss Twice Rule: If Day N is missed, Day N+1's only requirement is the 2-minute minimum version."
  ],
  "pitfalls": [
    "Attempting to overhaul 6 habits simultaneously on January 1st.",
    "Relying on vague motivation ('I want to read more') without a specific time, place, and physical cue.",
    "Increasing difficulty too fast in Week 2 before the cue-response loop is automatic.",
    "Keeping friction-free distractions (phone on desk, TV logged in) within arm's reach."
  ],
  "checklist": [
    "Habit Design Blueprint specifying Cue, Stack, 2-Minute Version, and Full Version.",
    "Physical and digital Friction Engineering checklist.",
    "30-day visual habit tracker with Never-Miss-Twice recovery protocol.",
    "Troubleshooting guide for travel and high-stress weeks."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
