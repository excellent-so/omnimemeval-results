# Excellent Recall 1.9.3 on OmniMemEval BEAM: run rules, fixed before the first scored call

Written 2026-12-13 (Pacific), before any answer or judge call of this run. The SHA-256 of this file is recorded
in `PREREG-BEAM-OFFICIAL-193.sha256` and in HQ task T-0644 before the first scored call. This replaces the
1.8.4 rules (`PREREG-BEAM-OFFICIAL.md`) for the published result; see Disclosures for what happened to that run.

## What is run

One full OmniMemEval run of Excellent Recall on **BEAM 100K** (20 conversations, 400 questions) and one on
**BEAM 10M** (10 conversations, 200 questions), under the board's shared pipeline, prompts and metric.

- **Primary result:** Recall with the engine's normal settings (default reading budget, 25,000 tokens).
- **Secondary result, fixed now:** the same engine with `RECALL_BUDGET=8000`, for a reading size close to other
  entries (about 5,000 to 9,000 tokens). Reported beside the primary, labelled secondary.
- **Breakdown, fixed now:** besides the full score, the score on the conversations held out from tuning since
  2026-12-10 (10M: 1, 6, 9, 10; 100K: 4, 5, 9, 12, 13, 16, 18, 20) and on the rest, computed from the same
  per-question records.

- **Uncertainty, fixed now:** besides the harness's per-question SD, a 95% bootstrap CI over whole conversations
  (10,000 resamples, seed `recall193-official`) for each Recall score, and a paired conversation-level bootstrap
  CI of the difference against Maasv's published per-question records
  (`github.com/maasv-ai/omnimemeval-results`, BEAM 100K and 10M releases) where the question ids match.

Both arms, both scales, the breakdown and the CIs are reported whatever the score. No arm, scale or setting is added or
dropped after seeing a score.

## Engine (what anyone can download)

- Excellent 1.9.3 for macOS, public download `https://excellent-downloads.nyc3.cdn.digitaloceanspaces.com/mac/Excellent-1.9.3.dmg` (must download byte-identical before the first paid call). DMG SHA-256 `4f7c35295b38e92bb25bf3d15622a5c8db2a099ccc3d593042ac53ec73b9c986`.
- Engine: `Excellent.app/Contents/MacOS/excellent-engine` from that DMG, SHA-256 `f3a63b9d5dbcbae97e48b3ff4682a262f86ecee11fd2ec0590ad30acc0cc85f3`, signed
  (Team ID X3P47YKV7W). `excellent-engine version` reports `1.9.3`. Source tag v1.9.3 at `423afb3730739b9190c7ac6f0f116931d78c5fa8` (closed source).
- Settings: engine defaults. No benchmark-specific setting, flag or build. Recall calls no generative or
  embedding model to store or search.

## Harness

- OmniMemEval `f231d8c815a165b8be730cc11976e3c9b08710f2` plus the Recall adapter on local branch
  `feat/recall-adapter` at commit `e31eb1a`, unchanged from the 1.8.4 rules. The adapter is not changed after the
  first scored call; documentation-only commits may follow.
- Adapter behaviour: one private engine home per harness user; each session written as one session log and indexed
  when added; search = `recall context` with the question verbatim, `--scope all`, `--as-of` one day after the
  newest stored message (`RECALL_AS_OF=last+1d`), harness `top_k` not used.
- Env files `.env.recall` (default) and `.env.recall-8k` (`RECALL_BUDGET=8000`), unchanged. Wrapper
  `run-official-193.sh`, which refuses to run if this file or the engine changed.

## Data

Same pinned files as the 1.8.4 rules:
- BEAM 100K: `Mohammadta/BEAM` revision `3205395e897e7318c7b094ef4e6047b9b82dbb03`, file `data/beam/beam_100k.json`
  SHA-256 `613b85b9e5eca98b88de25bedb7490f1dbf61ae4c361d544452feea19bfa18a3`.
- BEAM 10M: `Mohammadta/BEAM-10M` revision `9b2096193fe74e2837e4713e483351e19817773c`, file
  `data/beam/beam_10m_10m.json` SHA-256 `77532f4ec545f5b30ff39c235dc1829ead4ae628e6e14b1cb91f1f4dfe11f99f`.
- License CC BY-SA 4.0. Answer keys unmodified. Every question counts.

## Models and pipeline

- Answer `gpt-4.1-mini-2025-04-14`, judge `gpt-4o-mini-2024-07-18`, both direct OpenAI API. The harness's own BEAM
  answer prompt, rubric judge prompt, event-ordering prompt and nugget metric. One judge run (`--num-runs 1`).
- `./run-official-193.sh <env> --lib recall --scale <100k|10m> --version <name> --workers 2 --llm-workers 10
  --clear 1`, all other options at their defaults.
- Versions: `recall_v193_beam100k`, `recall_v193_beam10m` (primary); `recall_v193_b8k_beam100k`,
  `recall_v193_b8k_beam10m` (secondary).
- Order: all four retrievals first (local, free); then 100K primary, 10M primary, 100K 8k, 10M 8k.

## Rules

1. One full run per scale and arm. No rerun, partial rerun or re-judging to get a better number.
2. A failed call (network error, rate limit, timeout) may be retried through the harness's own resume, which keeps
   every finished row. A code fix is allowed only for a crash and only if it cannot change a row that already
   succeeded; each one is listed in the result. Earlier outputs are kept.
3. If a stage has to be redone because of a harness or adapter fault, the earlier outputs are kept and the redo is
   disclosed with the reason.
4. Spending: about $45 of OpenAI credit is available; this task stops before $40 total. Each paid stage is
   estimated from the saved search output before it starts.
5. Nothing is published, submitted or posted without Matt's OK.
6. Gate (Matt made this run a gate on 2026-12-13; the criterion is fixed here): continue to BEAM 1M, LongMemEval-S and LoCoMo only if the default arm's paired CI
   against Maasv includes zero or lies above it at one or both scales. If it lies wholly below zero at both
   scales, stop paid runs and report privately.

## Disclosures (go with every result)

- **Recall 1.9.3's retrieval was developed with BEAM.** Between 2026-12-10 and 2026-12-12 a development loop tuned
  general retrieval rules against BEAM conversations from the same 100K and 10M sets run here, graded privately
  by a different model family (Gemini). Earlier sessions of that loop saw every conversation. From 2026-12-10, 12
  conversations (listed above) were held out from tuning, so they are untuned since then but not unseen; we report
  them separately. The loop's rules forbade question text, ids, names, dates or topics in code; an
  independent audit during the loop flagged changes that fit only one data set, and those were reverted before
  release. Four further release audits reviewed the shipped code for correctness, privacy and cost.
- Recall's ranking was also developed on LongMemEval-S (399 of its 500 questions) and, in earlier cycles, on LoCoMo.
- The 1.8.4 run under `PREREG-BEAM-OFFICIAL.md` stopped on 2026-12-09 after 41 of 400 answers when the OpenAI
  credit ran out. No judge call ran, so no 1.8.4 official score was seen. It is superseded by this run, not
  completed; its outputs are kept. On 2026-12-06 we ran a private BEAM test of a 1.8.x pre-release build, graded by
  a different model family, and saw those scores.
- The engine is closed source and macOS-only; reproducing needs a Mac and the public DMG.
