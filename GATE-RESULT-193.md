# Recall 1.9.3 official BEAM run: gate result (2026-12-13)

Run under PREREG-BEAM-OFFICIAL-193.md (SHA-256 fee9f07f…). Public DMG verified byte-identical (4f7c3529…) before the
first paid call. All four arms: 0 failed units at search, answer and eval. Spend about $9.06 (token counts × list prices).
Analysis: `python3 -I tools/analyze_gate_193.py` → `results-193.json`. Maasv records: omnimemeval-results releases
beam100k-20261031-r2 (76.38) and beam10m-20261101-r2 (65.09); every question matched on conv, index and text.

| Arm | Score (95% CI) | vs Maasv (paired 95% CI) | Held-out | Held-out vs Maasv |
|---|---|---|---|---|
| 100K default | 75.88 (72.84 to 78.81) | -0.50 (-3.18 to +2.50) | 76.19 (n=160) | -0.47 (-4.83 to +3.40) |
| 10M default | 62.87 (58.29 to 67.63) | -2.22 (-7.55 to +3.72) | 65.35 (n=80) | -4.24 (-8.68 to +1.63) |
| 100K 8k | 74.60 (71.44 to 77.47) | -1.78 (-5.17 to +1.30) | 77.95 (n=160) | +1.30 (-1.03 to +3.95) |
| 10M 8k | 59.64 (55.14 to 64.37) | -5.45 (-9.82 to -0.83) | 63.21 (n=80) | -6.38 (-9.66 to -1.56) |

**Rule 6: PASS.** The default arm's paired CI against Maasv includes zero at both scales. Statistically tied with the
top of the table at both scales; point estimates are 0.5 and 2.2 points below. The 8k arm is below Maasv at 10M.
Nothing is published without Matt's OK (rule 5).
