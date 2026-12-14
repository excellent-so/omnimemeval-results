"""Pre-registered analysis for the Recall 1.9.3 BEAM run (PREREG-BEAM-OFFICIAL-193.md).
Conversation-level bootstrap CIs (10,000 resamples, seed 'recall193-official'), paired against Maasv's
published records matched on (conv_id, question_idx, question text), and the held-out breakdown. Stdlib only."""
import json, random, statistics, sys
from collections import defaultdict
from pathlib import Path
R = Path(__file__).resolve().parent.parent
HELD = {"100k": {"4","5","9","12","13","16","18","20"}, "10m": {"1","6","9","10"}}
MAASV = {"100k": next(R.glob("maasv-records/beam100k-20261031-r2/x/*/results/*/maasv_beam_judged.json")),
         "10m": next(R.glob("maasv-records/beam10m-20261101-r2/x/*/results/*/maasv_beam_judged.json"))}
def load(p):
    out = {}
    for _, es in json.loads(Path(p).read_text()).items():
        for e in es:
            ok = e.get("status") == "success"
            out[(e["conv_id"], e["question_idx"])] = (float(e["nugget_score"]) if ok else 0.0, e["question"], e["dimension"])
    return out
def boot(by_conv, n=10000, seed="recall193-official"):
    rng = random.Random(seed); convs = sorted(by_conv); res = []
    for _ in range(n):
        xs = [x for c in (rng.choice(convs) for _ in convs) for x in by_conv[c]]
        res.append(statistics.mean(xs))
    res.sort(); return res[int(0.025*n)], res[int(0.975*n)-1]
def pct(x): return f"{100*x:.2f}"
out = {}
for version, scale in [("recall_v193_beam100k","100k"),("recall_v193_beam10m","10m"),("recall_v193_b8k_beam100k","100k"),("recall_v193_b8k_beam10m","10m")]:
    r = load(R / f"results/beam/recall-{version}/recall_beam_judged.json")
    m = load(MAASV[scale])
    by, diff, mby = defaultdict(list), defaultdict(list), defaultdict(list)
    mism = 0
    for k, (s, q, _) in r.items():
        by[k[0]].append(s)
        if k in m:
            if m[k][1] != q: mism += 1; continue
            diff[k[0]].append(s - m[k][0]); mby[k[0]].append(m[k][0])
    allr = [s for v in by.values() for s in v]; alld = [d for v in diff.values() for d in v]
    lo, hi = boot(by); dlo, dhi = boot(diff)
    ho = {c: v for c, v in by.items() if c in HELD[scale]}; dv = {c: v for c, v in by.items() if c not in HELD[scale]}
    hod = {c: v for c, v in diff.items() if c in HELD[scale]}
    row = dict(version=version, scale=scale, n=len(allr), score=pct(statistics.mean(allr)), ci=[pct(lo), pct(hi)],
               matched=len(alld), text_mismatch=mism, maasv_matched=pct(statistics.mean([x for v in mby.values() for x in v])),
               diff=pct(statistics.mean(alld)), diff_ci=[pct(dlo), pct(dhi)],
               heldout_n=sum(map(len, ho.values())), heldout=pct(statistics.mean([s for v in ho.values() for s in v])),
               heldout_ci=[pct(x) for x in boot(ho)],
               heldout_diff=pct(statistics.mean([d for v in hod.values() for d in v])), heldout_diff_ci=[pct(x) for x in boot(hod)],
               dev_n=sum(map(len, dv.values())), dev=pct(statistics.mean([s for v in dv.values() for s in v])))
    out[version] = row; print(json.dumps(row))
(R / "results-193.json").write_text(json.dumps(out, indent=2) + "\n")
