#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="486"
SKILL_SLUG="pro-habit-design-friction-engineering"
REPO_URL="https://github.com/vbc-official/pro-habit-design-friction-engineering.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Target Habits (Build or Break)" "1-2 habits to build and/or 1-2 unwanted habits to reduce or eliminate."
  printf '  - %s: %s\n' "Current Daily Anchors" "Reliable existing routines (waking up, making coffee, closing laptop, brushing teeth)."
  printf '  - %s: %s\n' "Environment & Failure Triggers" "Where and when the habit happens, plus what usually derails consistency."
  printf '  - %s: %s\n' "Minimum Viable Time" "Realistic daily time available even on chaotic days."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Habit Design Blueprint specifying Cue, Stack, 2-Minute Version, and Full Version."
  printf '%s\n' "2. [ ] Physical and digital Friction Engineering checklist."
  printf '%s\n' "3. [ ] 30-day visual habit tracker with Never-Miss-Twice recovery protocol."
  printf '%s\n' "4. [ ] Troubleshooting guide for travel and high-stress weeks."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
