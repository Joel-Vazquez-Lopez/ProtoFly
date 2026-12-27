"""Generate and validate the locked 49zzp environment."""
from pathlib import Path
import numpy as np
import pandas as pd

PATH = Path("docs/49zzp-schedule.csv")


def schedule():
    switches = np.random.default_rng(492500).permutation([7, 8, 9, 10])
    records = []
    for h, switch in enumerate(switches):
        layout, first = [np.random.default_rng(base+h).integers(2, size=13) for base in (492510, 492520)]
        for t in range(switch+3):
            records.append([h, h%2, switch, t+1, 492501+100*h+t, layout[t], first[t]])
    return pd.DataFrame(records, columns="history initial switch episode seed layout first".split())


def load():
    df = pd.read_csv(PATH)
    pd.testing.assert_frame_equal(df, schedule())
    assert df.seed.is_unique
    return df


if __name__ == "__main__":
    schedule().to_csv(PATH, index=False)
    print(load().groupby("history").head(1))


def simulate(block, edges, trial, outcome, balanced=None, cohort='49zzw'):
    """Two workers process 0 then 3, or 1 then 2, balancing total steps."""
    if balanced is None:
        schedule_df, histories, tag = load(), [block, 3-block], "49zzp"
    else:
        schedule_df, histories, roots = balanced
        assert cohort in ("49zzw","49zzam")
        tag = cohort
    for h in histories:
        dest = Path(f"results/exp{tag}_{h}.npz")
        if dest.exists():
            continue
        rows = list(schedule_df[schedule_df.history == h].itertuples())
        split = rows[0].switch-1
        edges.trace.fill(0.)
        edges.log.clear()
        if balanced is not None:
            edges.whole.clear()
        records, samples, trajectories, traces = [], [], [], []
        for arm, episodes in [("prefix", rows[:split]), ("move", rows[split:]), ("stay", rows[split:])]:
            if arm == "move":
                fork = edges.trace.copy()
            if arm == "stay":
                edges.trace = fork.copy()
            for row in episodes:
                traces.append(edges.trace.copy())
                chosen, vector, scores, obs, path, pose, goals, order = trial(row.seed, row.layout, row.first)
                target = row.initial ^ int(arm == "move")
                contact, mn9 = outcome(pose, goals, vector, target, row.episode == 5)
                idx = len(records)
                records.append([row.episode, row.seed, row.layout, order[0], target, chosen, contact, mn9,
                                50*len(path), min(r[13] for r in path), *scores])
                samples.append(obs)
                trajectories.extend([[idx, row.episode, *r] for r in path])
                print(h, arm, records[-1], flush=True)
        tmp = dest.with_suffix(".partial.npz")
        extra = {}
        if balanced is not None:
            extra = dict(whole=np.stack(edges.whole), roots=roots)
        np.savez_compressed(tmp, **extra, records=records, samples=samples, diagnostics=edges.log,
                            trajectories=trajectories, traces=traces)
        tmp.replace(dest)
