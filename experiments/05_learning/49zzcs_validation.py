"""Prospective independent validation of bilateral two-spike feedback."""
from importlib import import_module
import sys

co = import_module("49zzco_fresh")

if __name__=="__main__":
    if sys.argv[1:]==["--freeze"]:
        print(co.load(True,two=True).groupby("history").head(1))
    else:
        co.report(two=True)
