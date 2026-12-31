"""A69. Separate active and passive drift and quantify steering changes at restart."""
import numpy as np
import pandas as pd
from noisy_body import trace
from noisy import SEEDS, schedule, BASE as REF, WINDOWS
from irregular_body import signals
from coordination_report import motion

BASE = "docs/phase2-a69-"


def analyze():
    a = pd.read_csv("docs/phase2-a67-restarts.csv")
    h = pd.read_csv("docs/phase2-a66-histories.csv").query('mode=="original"').set_index("seed")
    rows, records, steps = [], [], []
    with np.load("docs/phase2-a66-original.npz") as f:
        for seed in SEEDS:
            k = f"{seed}_original_"
            x, _, left, right = signals(seed, REF, WINDOWS)
            cmd = trace(seed, "a56")
            c = f[k+"control"]
            w = c[:,3].astype(bool)
            _,_,l = motion(f[k+"poses"])
            stop = schedule(seed)[-1][1]
            p = slice(stop-10, stop)
            moving = l[p][w[p]].sum()
            passive = l[p][~w[p]].sum()
            row = h.loc[seed]
            np.testing.assert_allclose(moving+passive,row.drift,atol=1e-10)
            rows.append([seed,row.upright,row.pause,.1*row.air_path,moving,passive,w[p].sum(),moving>passive])
            for i in range(stop-20,stop+20):
                records.append([seed,i-stop,x[i],left[i],right[i],w[i],l[i]])
            for r in a[a.seed==seed].itertuples():
                i = r.start//50
                prior = np.flatnonzero(w[:i])[-1]
                turn = 0. if cmd.clear_turn.iloc[i+1] else cmd.turn.iloc[i]
                diff = abs(turn-c[prior,1])
                steps.append([seed,r.start,r.stable,r.outgoing,(i-prior-1)*50,
                              f[k+"up"][r.start-1],c[prior,1],turn,diff,diff>.40])
    return dict(pauses=pd.DataFrame(rows,columns="seed upright pause limit moving passive walk_windows active_majority".split()),
                signals=pd.DataFrame(records,columns="seed relative_window forward left right walking distance".split()),
                jumps=pd.DataFrame(steps,columns="seed start stable outgoing stop_ms up previous turn delta flag".split()))


if __name__=="__main__":
    d = analyze()
    for name, frame in d.items():
        frame.to_csv(BASE+name+".csv", index=False)
    print(d["pauses"].query("not upright or not pause").round(4).to_string(index=False))
    j = d["jumps"]
    print(j.groupby(["stable","flag"]).size())
    print(j[~j.stable].to_string(index=False))
    for seed, h in d["signals"].query("-10<=relative_window<0").groupby("seed"):
        if h.walking.any():
            print(seed,h.forward.tolist(),h.walking.sum(),np.round(h.left+h.right,1).tolist())
