"""A71. Hysteresis on a short trailing history of unsigned contrast."""
from ambiguity import analyze, commands as baseline, signals, noisy

BASE = "docs/phase2-a71-"


def commands(seed, base=noisy.BASE, windows=noisy.WINDOWS):
    d = baseline(seed,base,windows,suppress=False)
    _,_,left,right = signals(seed,base,windows)
    history = []
    held = False
    for i,(l,r) in enumerate(zip(left,right),1):
        if l+r<1:
            history = []
            held = False
        else:
            history = history[-7:]+[abs(l-r)/(l+r)]
            mean = sum(history)/len(history)
            if held:
                if mean>.45 or min(history[-2:])>=.4:
                    held = False
            elif len(history)>=5 and mean<.35:
                held = True
        d.loc[i,"block"] = held
        d.loc[i,"walking"] = d.loc[i,"baseline"] and not held
    return d


if __name__=="__main__":
    f = analyze(commands)
    for name,v in f.items():
        v.to_csv(BASE+name+".csv", index=False)
    print(f["histories"].groupby(["panel","rule"]).sum().to_string())
    print(f["changes"].groupby(["panel","strong","weak"]).size())
