# Excellent 1.9.3 on OmniMemEval BEAM 1M and LongMemEval-S: run rules, fixed before the first scored call

Written 2026-12-13 (Pacific), after the BEAM 100K/10M run (PREREG-BEAM-OFFICIAL-193.md) passed its gate, and before
any answer or judge call of these runs. Search outputs (steps 1 to 2) already exist; no answer, judge or score of
these runs has been seen. Same engine, harness, adapter, models and env file as PREREG-BEAM-OFFICIAL-193.md
(Excellent 1.9.3, engine SHA-256 f3a63b9d5dbcbae97e48b3ff4682a262f86ecee11fd2ec0590ad30acc0cc85f3; OmniMemEval
f231d8c plus the adapter at e31eb1a, under the name `recall`; `.env.recall`, engine defaults).

## What is run

- **BEAM 1M**: 35 conversations, 700 questions. `data/beam/beam_1m.json` from `prepare_beam.py --scale 1m`
  (`Mohammadta/BEAM` split 1M), SHA-256 `d72370298a5bf37e2b4314b77d2fff4401787a5c3bdae71db806895d1eb4ceb5`. Version `excellent_v193_beam1m`.
- **LongMemEval-S**: 500 questions. `data/longmemeval/longmemeval_s_cleaned.json` from `prepare_longmemeval.py`
  (`xiaowu0162/longmemeval-cleaned`), SHA-256 `d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`. Version `excellent_v193_lme`.
- Engine defaults only (25,000-token budget). No 8k arm: not enough credit for both.
- **Not run: LoCoMo.** At engine defaults the reading packet averages about 44,000 tokens, close to a whole LoCoMo
  conversation, and answering 1,540 questions would cost about $29, more than the credit left. Decided from the
  search output's size before any answer or score.

## Analysis, fixed now

- Harness score and per-question SD; 95% bootstrap CI over conversations (BEAM) or questions (LongMemEval, one
  conversation per question), 10,000 resamples, seed `recall193-next`.
- LongMemEval-S: paired bootstrap CI of the difference against Maasv's published per-question records
  (`maasv-ai/omnimemeval-results`, release `lme-20261101-r2`), matched on question id. BEAM 1M: no shared-table
  results exist to pair with; reported alone.
- Both results are reported whatever the score, with the disclosures below.

## Rules

1. One run each: `./run-next-193.sh <run_beam_eval.sh|run_lme_eval.sh> .env.recall --lib recall [--scale 1m]
   --version <name> --workers 2 --llm-workers 10 --from-step 3` (steps 1 to 2 ran with `--clear 1` defaults).
   Order: BEAM 1M, then LongMemEval-S. No rerun or re-judging for a better number.
2. Failed calls may resume through the harness; a crash fix may not change a finished row; both are disclosed.
3. Spending: estimated $7.63 (BEAM 1M) and $5.45 (LongMemEval-S) from the saved search output. Stop if the OpenAI
   balance would fall below $5.
4. Publishing follows Matt's instruction of 2026-12-13 to submit and to run these benchmarks as long as the results
   can be stated publicly; nothing is posted beyond the records repo and the OmniMemEval PR without his OK.

## Disclosures

- Everything in PREREG-BEAM-OFFICIAL-193.md's Disclosures applies.
- **LongMemEval-S:** Excellent's ranking was developed on 399 of these 500 questions; 101 were held out from that
  work. This run reports the full 500 only (the held-out id list is kept unopened by the people running it).
- **BEAM 1M:** never used in development; first downloaded for this run.
