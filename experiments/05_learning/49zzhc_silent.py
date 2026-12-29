"""Complementary screen for silent sources of the 17 PAM partners."""
from importlib import import_module

import numpy as np

hb = import_module("49zzhb_relays")
gz = hb.gz


def targets():
    return np.setdiff1d(gz.read("ha-edges").source,hb.targets())


def audit(e,counts):
    posts = targets()
    assert len(posts)==202
    s,g = hb.check(e,counts,posts)
    assert not g[g.measure=="output"].active.any()
    return s,g


def routes(s,g):
    posts = np.unique(s.target[s.increase|s.decrease])
    links = gz.read("ha-edges")
    return links[links.source.isin(posts)].rename(columns={"target":"pam","source":"target"}).merge(g,on="target")


if __name__=="__main__":
    gz.run("hc",targets(),audit)
    r = routes(gz.read("hc-sources"),gz.read("hc-summary"))
    print(r.iloc[:,:5].drop_duplicates().head(15))
    r.to_csv("docs/49zzhc-routes.csv",index=False)
