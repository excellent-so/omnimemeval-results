# Excellent on OmniMemEval: run records

Per-question records, configuration and analysis for Excellent's runs on the
[OmniMemEval](https://github.com/MemTensor/OmniMemEval) user-memory benchmarks. The records themselves are release
assets; this repository holds what you need to check them.

Excellent's memory feature is called Recall, so the run names and the pre-registration say `recall`. The system
under test is Excellent 1.9.3.

## BEAM, 2026-12-13 (release `beam-20261213`)

| Arm | BEAM 100K (400 questions) | BEAM 10M (200 questions) |
|---|---|---|
| Primary: engine defaults (25,000-token reading budget) | **75.88** ± 33.82 · 22,372 context tokens | **62.87** ± 39.23 · 25,137 context tokens |
| Secondary: `RECALL_BUDGET=8000` | 74.60 ± 33.63 · 8,123 context tokens | 59.64 ± 39.27 · 8,138 context tokens |

Nugget score, ± is the per-question SD the harness reports. Context tokens = answer prompt tokens / answer calls.
Every question was searched, answered and judged: 0 failed, 0 skipped, denominators 400 and 200.

95% bootstrap intervals over whole conversations (10,000 resamples, seed `recall193-official`), and paired against
Maasv v0.4.48's published records (`maasv-ai/omnimemeval-results`, releases `beam100k-20261031-r2` and
`beam10m-20261101-r2`; every question matched on conversation, index and question text):

| Arm | Score CI | Difference vs Maasv (paired CI) |
|---|---|---|
| 100K primary | 72.84 to 78.81 | −0.50 (−3.18 to +2.50) |
| 10M primary | 58.29 to 67.63 | −2.22 (−7.55 to +3.72) |
| 100K secondary | 71.44 to 77.47 | −1.78 (−5.17 to +1.30) |
| 10M secondary | 55.14 to 64.37 | −5.45 (−9.82 to −0.83) |

Scores on the conversations held out from tuning, and the rest, are in `results-193.json` and `GATE-RESULT-193.md`.

### What was run

- **Engine:** Excellent 1.9.3 for macOS, public DMG
  `https://excellent-downloads.nyc3.cdn.digitaloceanspaces.com/mac/Excellent-1.9.3.dmg`
  (SHA-256 `4f7c35295b38e92bb25bf3d15622a5c8db2a099ccc3d593042ac53ec73b9c986`). The program is
  `Excellent.app/Contents/MacOS/excellent-engine` (SHA-256 in `config/ENGINE.sha256`), signed by Team ID X3P47YKV7W.
  Engine defaults; no benchmark-specific setting or build. It calls no generative or embedding model to store or
  search. Closed source, macOS on Apple silicon only.
- **Harness:** OmniMemEval `f231d8c` plus the Excellent adapter (proposed upstream as `excellent`; these runs used
  it under its earlier name `recall`, with `RECALL_*` settings; the code is otherwise the same). No pipeline, prompt
  or metric change.
- **Data:** BEAM 100K `Mohammadta/BEAM` revision `3205395e`, `beam_100k.json` SHA-256 `613b85b9…a18a3`; BEAM 10M
  `Mohammadta/BEAM-10M` revision `9b209619`, `beam_10m_10m.json` SHA-256 `77532f4e…1f99f`. Answer keys unmodified.
- **Models:** answers `gpt-4.1-mini-2025-04-14`, judge `gpt-4o-mini-2024-07-18`, direct OpenAI API, one judge run.
- **Commands:** `tools/run-official-193.sh <env> --lib recall --scale <100k|10m> --version <name> --workers 2
  --llm-workers 10`, run in two invocations per arm: steps 1 to 2 (ingest with `--clear 1`, and search) for all four
  arms first, then steps 3 to 6 (`--from-step 3`) in the order 100K primary, 10M primary, 100K secondary, 10M
  secondary. The pre-registration wrote the command as one invocation; the split changes no output. Each arm ran
  once; nothing was rerun or re-judged.
- **Pre-registration:** `PREREG-BEAM-OFFICIAL-193.md`, written before the first answer or judge call (SHA-256 in
  `PREREG-BEAM-OFFICIAL-193.sha256`). It fixed both arms, both scales, the held-out breakdown, the intervals and a
  go/no-go rule before any score was seen.

### Disclosures

Excellent's retrieval was developed with BEAM conversations from these same sets (2026-12-10 to 12-12, privately
graded by a different model family), and earlier on LongMemEval-S and LoCoMo. Twelve conversations were held out from
tuning from 2026-12-10 and are reported separately. The pre-registration's Disclosures section has the full account,
including a stopped 1.8.4 run that saw no score.

### Checking the records

Download `excellent-omnimemeval-beam-20261213.tar.gz` from the release and unpack it here. Then:

```bash
python3 tools/recompute_beam.py results/beam/recall-recall_v193_beam100k   # coverage and the mean, from the records
python3 tools/analyze_gate_193.py   # intervals; needs Maasv's two releases unpacked under maasv-records/
```

Each run folder holds the harness's own files: search results, responses, judged records, grades, token usage,
status files, the experiment config and the env snapshot (credentials are never in it).

## License

The records contain BEAM questions, answer keys and conversation text, under CC BY-SA 4.0
([BEAM](https://github.com/mohammadtavakoli78/BEAM)); the records are shared under the same license. The scripts are
MIT.
