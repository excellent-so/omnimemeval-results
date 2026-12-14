#!/bin/sh
# Same engine and checks as run-official-193.sh, for the follow-on benchmarks (BEAM 1M, LongMemEval-S, LoCoMo).
#   ./run-next-193.sh <run script, e.g. run_lme_eval.sh> <env file> <args...>
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
ENGINE="$HERE/engine-1.9.3/excellent-engine"
[ "$(shasum -a 256 "$ENGINE" | cut -d' ' -f1)" = "$(cut -d' ' -f1 "$HERE/engine-1.9.3/ENGINE.sha256")" ] || { echo "engine hash mismatch" >&2; exit 3; }
SCRIPT=$1; ENVF=$2; shift 2
export RECALL_ENGINE="$ENGINE" RECALL_WORK_DIR="$HERE/work/excellent-193-next"
KEY=$(security find-generic-password -a recall-research -s excellent-research-openai -w)
export ANSWER_API_KEY="$KEY" EVAL_API_KEY="$KEY"
unset KEY
export PATH="$HERE/.venv/bin:$PATH"
cd "$HERE/OmniMemEval"
exec "./scripts/$SCRIPT" --env "$ENVF" "$@"
