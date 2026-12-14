#!/bin/sh
# Runs the OmniMemEval BEAM pipeline for Recall 1.9.3. The OpenAI key comes from the Keychain into this
# process's environment only; it is never written to a file or printed.
#   ./run-official-193.sh <env file in OmniMemEval/> <run_beam_eval.sh args...>
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
ENGINE="$HERE/engine-1.9.3/excellent-engine"
[ "$(shasum -a 256 "$ENGINE" | cut -d' ' -f1)" = "$(cut -d' ' -f1 "$HERE/engine-1.9.3/ENGINE.sha256")" ] || { echo "engine hash mismatch" >&2; exit 3; }
grep -q "$(cut -d' ' -f1 "$HERE/engine-1.9.3/ENGINE.sha256")" "$HERE/PREREG-BEAM-OFFICIAL-193.md" || { echo "engine not the pre-registered one" >&2; exit 3; }
[ "$(shasum -a 256 "$HERE/PREREG-BEAM-OFFICIAL-193.md" | cut -d' ' -f1)" = "$(cut -d' ' -f1 "$HERE/PREREG-BEAM-OFFICIAL-193.sha256")" ] || { echo "rules file changed" >&2; exit 3; }
ENVF=$1; shift
export RECALL_ENGINE="$ENGINE" RECALL_WORK_DIR="$HERE/work/recall-193"
KEY=$(security find-generic-password -a recall-research -s excellent-research-openai -w)
export ANSWER_API_KEY="$KEY" EVAL_API_KEY="$KEY"
unset KEY
export PATH="$HERE/.venv/bin:$PATH"
cd "$HERE/OmniMemEval"
exec ./scripts/run_beam_eval.sh --env "$ENVF" "$@"
