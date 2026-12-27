"""49zzw. Eight balanced histories. Separate streams for switch time and placement."""
import numpy as np
import pandas as pd

PATH = "docs/49zzw-schedule.csv"


def schedule(base=495000):
    timing = np.random.default_rng(base)
    sensory = np.random.default_rng(base+1)
    rows = []
    for initial in (0, 1):
        switches = timing.permutation([7, 7, 8, 8])
        prefix = np.stack([sensory.permutation(4) for _ in range(7)])
        post = np.stack([sensory.permutation(4) for _ in range(4)])
        for k, s in enumerate(switches):
            h = initial+2*k
            for t, combo in enumerate(np.r_[prefix[:s-1,k], post[:,k]]):
                rows.append([h, initial, s, t+1, base+101+100*h+t, combo//2, combo%2])
    return pd.DataFrame(rows, columns="history initial switch episode seed layout first".split()).sort_values(
        ["history","episode"], ignore_index=True)


def load():
    df = pd.read_csv(PATH)
    pd.testing.assert_frame_equal(df, schedule())
    assert len(df) == df.seed.nunique() == 84
    return df


if __name__ == "__main__":
    schedule().to_csv(PATH,index=False)
    print(load().groupby("history").head(1))
