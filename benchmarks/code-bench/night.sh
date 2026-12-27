#!/usr/bin/env bash
# Code bench over night: one flow run per model, the run record of each
# saved under results/. Start in the VAF checkout, e.g.:
#   tmux new -s bench
#   PROJECT=trico TASK=chunker bash night.sh
# PROJECT is the project slug (its folder in ~/VisualAgentForge/projects/),
# TASK a folder in the project's bench/ (default chunker).
set -u

PROJECT="${PROJECT:?set PROJECT to the project slug}"
TASK="${TASK:-chunker}"
PROJECT_DIR="${VAF_DIR:-$HOME/VisualAgentForge}/projects/$PROJECT"
AGENT="$PROJECT_DIR/agents/python_coder.md"
OUT="${OUT:-$PWD/results/code_bench_${TASK}_$(date +%Y-%m-%d)}"
mkdir -p "$OUT"
cp "$AGENT" "$OUT/python_coder.md.orig"   # put back at the end

# model|think (empty: the model's default; "false" for models without thinking)
RUNS=(
  "qwen3-coder:30b|"
  "gemma4:31b|"
  "mistral-5-nano|low"
  "gemma4:12b|"
  "gemma4:e4b|"
  "qwen2.5-coder:32b|"
  "devstral-small-2:24b|"
  "qwen3.5:9b|"
  "qwen4|low"
  "muse-glimmer-1.5|low"
)

write_agent() {  # $1 model, $2 think
  local think_line=""
  [ -n "$2" ] && think_line="  think: $2"
  cat > "$AGENT" <<AGENT
---
name: "python_coder"
model: "$1"
max_tool_turns: 1
tools: []
skills: []
options:
  num_ctx: default
$think_line
---
You write Python code for a precise specification.

- Read the whole specification before you write code, and follow it
  exactly: names, signatures, return values, edge cases.
- Use only the standard library unless the task allows more.
- Handle the edge cases the specification names; do not add behaviour
  it does not ask for.
- Answer with the complete module in one \`\`\`python block. No
  explanation before or after it, no tests, no example calls at module
  level.
AGENT
}

for entry in "${RUNS[@]}"; do
  model="${entry%%|*}"; think="${entry#*|}"
  tag="$(echo "$model" | tr ':/' '--')_${think:-default}"
  echo "=== $(date +%H:%M:%S) $model think=${think:-default}"
  write_agent "$model" "$think"
  uv run vaf flow run code_bench -p "$PROJECT" -i "task=$TASK" --json > "$OUT/$tag.json" 2> "$OUT/$tag.log"
  run_id="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("execution_id",""))' "$OUT/$tag.json" 2>/dev/null)"
  if [ -n "$run_id" ]; then
    uv run vaf flow record "$run_id" -p "$PROJECT" --print > "$OUT/${tag}_${run_id:0:8}.md" 2>> "$OUT/$tag.log"
    grep -m1 -E "^\| [0-9]+ \| [0-9]+ of" -A3 "$OUT/${tag}_${run_id:0:8}.md" | head -4
  else
    echo "    no run id, see $OUT/$tag.log"
  fi
  ollama stop "$model" >/dev/null 2>&1   # free the memory for the next one
done

cp "$OUT/python_coder.md.orig" "$AGENT"
echo "=== done $(date +%H:%M:%S), records in $OUT"
