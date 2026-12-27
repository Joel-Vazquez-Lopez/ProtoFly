"""49zzaz. Upper bound on retiming the same direct events."""
import numpy as np
import pandas as pd


def response(t):
    return (np.exp(-t/20)-np.exp(-t/5))/3


def calculate():
    df = pd.read_csv("docs/49zzay-voltage.csv")
    events = pd.read_csv("docs/49zzay-events.csv")
    continuous = np.log(4)/(1/5-1/20)
    neighbors = np.array([np.floor(continuous*10),np.ceil(continuous*10)])/10
    t = neighbors[np.argmax(response(neighbors))]
    assert response(t)<=response(continuous)+1e-14
    kernel = response(np.arange(1,10001)/10)
    np.testing.assert_allclose(kernel.max(),response(t))
    rows = []
    for r in df.itertuples():
        arrivals = np.rint(events.loc[events.history==r.history,"ms"].to_numpy()*10).astype(int)+19
        assert len(arrivals)==r.spikes
        actual = np.zeros(10000)
        for i in arrivals:
            actual[i:] += kernel[:10000-i]*r.weight_mv
        np.testing.assert_allclose(actual.mean(),r.direct,atol=1e-10)
        unit = r.weight_mv*response(t)
        upper = unit*r.spikes
        assert actual.max()<=upper+1e-12
        minimum = int(np.floor((-45-r.base_peak)/unit))+1
        rows.append([r.history,r.spikes,t,unit,actual.max(),upper,r.base_peak+upper,
                     -45-r.base_peak-upper,minimum])
    return pd.DataFrame(rows,columns="history spikes peak_ms unit_mv recorded_mv upper_mv peak_bound gap minimum".split())


if __name__=="__main__":
    table = calculate()
    print(table.round(6).to_string(index=False))
    table.to_csv("docs/49zzaz-bound.csv",index=False)
