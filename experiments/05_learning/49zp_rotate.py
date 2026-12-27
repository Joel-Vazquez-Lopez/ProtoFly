"""49zp. Isolate response rotation at the original geometry."""
import argparse
from importlib import import_module


def report():
    import pandas as pd
    import_module("49zm_report").report("fresh", rotation=True)
    old, new = [pd.read_csv("docs/"+path).set_index(["arm", "seed", "layout", "reward"])
                for path in ("49zm-fresh.csv", "49zp-rotate.csv")]
    pd.testing.assert_frame_equal(old.loc["frozen"], new.loc["frozen"])
    a, b = old.loc["live"], new.loc["live"]
    rescued = ((a.timeout == 1) & (b.correct == 1)).sum()
    print("rescued", rescued, "new misses", ((a.correct == 1) & (b.correct == 0)).sum(),
          "wrong", b.wrong.sum())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", action="store_true")
    if parser.parse_args().report:
        report()
    else:
        import_module("49zm_choice").main("fresh", rotation=True)
