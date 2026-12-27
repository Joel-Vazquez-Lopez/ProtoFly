"""One-update retention test on fixed 49zzw histories."""
from pathlib import Path
import numpy as np
import pandas as pd


def conditions(h, center):
    df = pd.read_csv("docs/49zzw-results.csv")
    df = df[df.history == h]
    with np.load(f"results/exp49zzw_{h}.npz") as r:
        for context, rows in enumerate([df[df.episode == 6], df[(df.arm == "move") & (df.offset == 1)]]):
            row, = rows.itertuples()
            t = row.trial - 1
            prev = df[df.trial == t].iloc[0]
            assert prev.contact == prev.chosen and prev.episode + 1 == row.episode
            side = r["diagnostics"][2*t:2*t+2,0].astype(int)
            x = r["samples"][t] - center[side]
            i = int(prev["first"]) ^ int(prev.chosen)
            delta = x[i] - x[1-i]
            negative = prev.mn9 < 30
            assert context or negative
            update = (-1 if negative else 1)*(delta/max(1.,np.linalg.norm(delta)))
            hold = r["traces"][t]
            decay = .6*hold
            actual = decay + update
            np.testing.assert_array_equal(actual,r["traces"][t+1])
            modes = dict(actual=actual, retain=hold+update if negative else actual)
            if not context:
                modes.update(hold=hold,decay=decay)
            for draw in range(2):
                seed = 4960000 + 100*h + 10*context + draw
                for mode, trace in modes.items():
                    yield (h,context,draw,seed,mode,row.sugar,row.layout,row.first,int(negative)),trace


def simulate(histories,edges,trial):
    for h in histories:
        dest = Path(f"results/exp49zzaf_{h}.npz")
        if dest.exists():
            continue
        data = []
        for key, trace in conditions(h,edges.center):
            _,_,_,seed,mode,_,layout,first,_ = key
            edges.trace = trace.copy()
            edges.log.clear()
            edges.whole.clear()
            _,d,scores = trial(seed,layout,first,observe_only=True)
            np.testing.assert_array_equal(trace,edges.trace)
            np.testing.assert_allclose(d[:,1:] @ edges.beta,scores,atol=1e-7,rtol=0)
            data.append(d)
            print(seed,mode,scores,flush=True)
        np.savez_compressed(dest,diag=data)
