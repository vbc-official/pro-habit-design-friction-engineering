import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
