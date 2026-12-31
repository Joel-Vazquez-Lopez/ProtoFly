"""A81. Publish only the variants that passed the archived command screen."""
import pandas as pd
from burst import BASE, commands, passed
from handover_report import publish


if __name__=="__main__":
    scores = pd.read_csv(BASE+"screen.csv")
    modes = [name for name,h in scores.groupby("mode") if passed(h)]
    assert modes==["memory"]
    publish(81,modes,commands)
