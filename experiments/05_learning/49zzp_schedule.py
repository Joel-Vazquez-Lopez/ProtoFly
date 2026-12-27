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
