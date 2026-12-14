# Excellent 1.9.3: BEAM 1M and LongMemEval-S results (2026-12-13)

Run under PREREG-NEXT-193.md (SHA-256 8791c5d0…). Analysis: `python3 -I tools/analyze_next_193.py` → `results-next-193.json`.
Spend about $13.43 (token counts × list prices; LongMemEval judge tokens are not logged by the harness, ~$0.10).

| Benchmark | Score (95% CI) | Context tokens / question | Coverage |
|---|---|---|---|
| BEAM 1M (700 q) | 74.86 ± 31.21 (72.84 to 76.89) | 25,122 | 700/700, 0 failed |
| LongMemEval-S (500 q) | 83.80 (80.40 to 87.00) | 25,247 | 500/500, 0 failed |

LongMemEval-S vs Maasv (published records lme-20261101-r2, 500 matched on index and question text): 91.20;
difference −7.40 (paired CI −10.60 to −4.20): below Maasv. On the shared table Excellent would be 7th of 17 on
LongMemEval-S. By category: single-session-user 95.71, single-session-assistant 98.21, preference 80.00,
knowledge-update 84.62, temporal 78.95, multi-session 76.69.

BEAM 1M: the shared table has no reproduced 1M column, so there is no like-for-like comparison.

Disclosed: the LongMemEval-S judge step (step 4) crashed at start because the run environment lacked the harness's
NLP-metric packages (`transformers` and others in requirements_user_memory.txt). They were installed and the run
resumed with `--from-step 4`; all 500 answers were already saved and unchanged (rule 2). Excellent's ranking was
developed on 399 of the 500 LongMemEval-S questions.
