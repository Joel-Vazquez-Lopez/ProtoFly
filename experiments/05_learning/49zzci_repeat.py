"""49zzci. Exact proxy replication with an independent manifest."""
from importlib import import_module
import sys

ch = import_module("49zzch_live")


def load(freeze=False):
    return ch.bw.load(freeze,tag="49zzci",base=504000)


if __name__=="__main__":
    if sys.argv[1:]==["--freeze"]:
        print(load(True).groupby("history").head(1))
    else:
        ch.bw.paired.report("49zzci",load,ch.bw.audit_contacts,ch.reconstruct)
