"""Recompute a BEAM run's reported numbers from the harness's own output files.

Usage: python recompute_beam.py <results/beam/recall-<version> folder> [<BEAM data file>]

Checks that every question has exactly one record at every stage, recomputes the nugget score mean (all
questions in the denominator; a non-success row counts as 0 and is listed), the per-dimension means, and Context
Tokens (answer prompt tokens / answer calls) from token_usage_answer.json. Given the BEAM data file, also checks
each record's question and conversation against it and prints the file's SHA-256. Standard library only.
"""
import ast
import hashlib
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path


def load(folder: Path, name: str):
    files = sorted(folder.glob(f"*_beam_{name}.json"))
    if not files:
        return None
    return json.loads(files[0].read_text())


def rows(data):
    for user, entries in (data or {}).items():
        for e in entries:
            yield user, e


def main():
    folder = Path(sys.argv[1])
    search, judged = load(folder, "search_results"), load(folder, "judged")
    if judged is None:
        sys.exit(f"no *_beam_judged.json in {folder}")
    keys = [e["key"] for _, e in rows(judged)]
    assert len(keys) == len(set(keys)), "duplicate question keys in judged records"
    if search is not None:
        skeys = {e["key"] for _, e in rows(search)}
        assert skeys == set(keys), f"search has {len(skeys)} keys, judged {len(keys)}; they differ"
    scores, by_dim, bad = [], defaultdict(list), []
    for user, e in rows(judged):
        ok = e.get("status", "success") == "success" and isinstance(e.get("nugget_score"), (int, float))
        s = float(e["nugget_score"]) if ok else 0.0
        if not ok:
            bad.append((e["key"], e.get("status")))
        scores.append(s)
        by_dim[e.get("dimension", "?")].append(s)
    print(f"questions {len(scores)}  non-success {len(bad)}  {bad[:5]}")
    print(f"nugget score mean {100 * statistics.mean(scores):.2f}  (population std {100 * statistics.pstdev(scores):.2f})")
    for d in sorted(by_dim):
        print(f"  {d:28s} n={len(by_dim[d]):3d}  {100 * statistics.mean(by_dim[d]):6.2f}")
    usage_path = folder / "token_usage_answer.json"
    if usage_path.exists():
        u = json.loads(usage_path.read_text())
        a = u.get("modules", {}).get("ANSWER", {})
        prompt, calls = a.get("prompt_tokens"), a.get("call_count")
        print(f"answer model {a.get('model')}  calls {calls:,}  prompt tokens {prompt:,}  completion tokens "
              f"{a.get('completion_tokens', 0):,}  estimated-prompt calls {a.get('estimated_prompt_call_count', 0)}")
        print(f"context tokens {prompt / calls:,.0f}")
    if len(sys.argv) > 2:
        data = Path(sys.argv[2])
        print("data sha256", hashlib.sha256(data.read_bytes()).hexdigest())
        questions = {}
        for line in data.open(encoding="utf-8"):
            c = json.loads(line)
            pq = c["probing_questions"]
            pq = ast.literal_eval(pq) if isinstance(pq, str) else pq
            for dim, ql in pq.items():
                for q in ql:
                    questions.setdefault(str(c["conversation_id"]), []).append((dim, q.get("question", "")))
        checked = 0
        for _, e in rows(judged):
            conv = str(e["conv_id"])
            assert (e["dimension"], e["question"]) in questions[conv], ("question not in data", e["key"])
            checked += 1
        total = sum(len(v) for v in questions.values())
        print(f"records matched to the data: {checked} of the data's {total} questions")


if __name__ == "__main__":
    main()
