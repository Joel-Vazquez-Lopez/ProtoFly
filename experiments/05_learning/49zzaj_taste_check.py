"""49zzaj. Fixed bilateral CB0573 rule on unselected sniff windows and other contacts."""
import numpy as np
import pandas as pd

ROOTS = [720575940625867056,720575940631349335]


def main():
    df = pd.read_csv("docs/49zzw-results.csv")
    sniffs,contacts = [],[]
    for h in range(8):
        g = df[df.history==h]
        with np.load(f"results/exp49zzw_{h}.npz") as r:
            ids = np.searchsorted(r["roots"],ROOTS)
            np.testing.assert_array_equal(r["roots"][ids],ROOTS)
            counts = r["whole"][:,ids].reshape(-1,2,2)
            for row in g.itertuples():
                for slot in (0,1):
                    sniffs.append([h,row.trial,slot,row.first^slot,*counts[row.trial,slot]])
        with np.load(f"results/exp49zzaj_{h}.npz") as r:
            for i,row in enumerate(g[g.episode.isin([2,5])].itertuples()):
                contacts.append([h,row.episode,row.contact,row.delivered,row.mn9,*r["whole"][i,ids]])
    a = pd.DataFrame(sniffs,columns="history trial slot odor left right".split())
    b = pd.DataFrame(contacts,columns="history episode contact delivered mn9 left right".split())
    for data in (a,b):
        data["detected"] = (data.left>0)&(data.right>0)
    assert len(a)==232 and len(b)==16 and b.delivered.sum()==8
    print("sniff positives", (a[["left","right","detected"]]>0).sum())
    b["mn9_detected"] = b.mn9>=30
    print(b.to_string(index=False))
    print("passes",not a.detected.any() and b.detected.eq(b.delivered).all())
    a.to_csv("docs/49zzaj-sniffs.csv",index=False)
    b.to_csv("docs/49zzaj-contacts.csv",index=False)


if __name__=="__main__":
    main()
