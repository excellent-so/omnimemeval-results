"""Pre-registered analysis for PREREG-NEXT-193.md: BEAM 1M and LongMemEval-S (Excellent 1.9.3). Stdlib only.
Bootstrap CIs (10,000 resamples, seed 'recall193-next'): BEAM over conversations, LongMemEval over questions;
LongMemEval paired against Maasv's published records, matched on question index and question text."""
import ast, json, random, statistics
from collections import defaultdict
from pathlib import Path
R = Path(__file__).resolve().parent.parent
SEED = "recall193-next"
def boot(groups, n=10000):
    rng = random.Random(SEED); keys = sorted(groups); res = []
    for _ in range(n):
        xs = [x for k in (rng.choice(keys) for _ in keys) for x in groups[k]]
        res.append(statistics.mean(xs))
    res.sort(); return res[int(0.025*n)], res[int(0.975*n)-1]
pct = lambda x: f"{100*x:.2f}"
out = {}
# BEAM 1M
d = json.loads((R / "results/beam/recall-excellent_v193_beam1m/recall_beam_judged.json").read_text())
by = defaultdict(list)
for _, es in d.items():
    for e in es:
        by[e["conv_id"]].append(float(e["nugget_score"]) if e.get("status") == "success" else 0.0)
allb = [x for v in by.values() for x in v]
out["beam1m"] = dict(n=len(allb), score=pct(statistics.mean(allb)), sd=pct(statistics.pstdev(allb)), ci=[pct(x) for x in boot(by)])
# LongMemEval-S
def lme(p):
    rows = {}
    for uid, es in json.loads(Path(p).read_text()).items():
        for e in (es if isinstance(es, list) else [es]):
            ok = e.get("status") == "success"
            j = ast.literal_eval(e["llm_judgments"]) if isinstance(e["llm_judgments"], str) else e["llm_judgments"]
            s = statistics.mean(1.0 if v else 0.0 for v in j.values()) if ok else 0.0
            rows[uid.rsplit("_", 1)[1]] = (s, e["question"], e.get("category"))
    return rows
r = lme(R / "results/lme/recall-excellent_v193_lme/recall_lme_judged.json")
m = lme(next(R.glob("maasv-records/lme-20261101-r2/x/*/results/*/maasv_lme_judged.json")))
single = {k: [v[0]] for k, v in r.items()}
pairs = {k: [r[k][0] - m[k][0]] for k in r if k in m and m[k][1] == r[k][1]}
cat = defaultdict(list)
for s, _, c in r.values(): cat[c].append(s)
out["lme"] = dict(n=len(r), score=pct(statistics.mean(v[0] for v in r.values())), ci=[pct(x) for x in boot(single)],
                  matched=len(pairs), maasv_matched=pct(statistics.mean(m[k][0] for k in pairs)),
                  diff=pct(statistics.mean(v[0] for v in pairs.values())), diff_ci=[pct(x) for x in boot(pairs)],
                  by_category={c: [len(v), pct(statistics.mean(v))] for c, v in sorted(cat.items())})
print(json.dumps(out, indent=1))
(R / "results-next-193.json").write_text(json.dumps(out, indent=2) + "\n")
