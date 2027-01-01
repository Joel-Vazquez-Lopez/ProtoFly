"""Replot A113 from its published interval table."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

base = "docs/phase2-a113-"
g = pd.read_csv(base+"gates.csv")
fig,ax = plt.subplots(figsize=(8,4.2))
fig.subplots_adjust(left=.26,bottom=.22,top=.76,right=.96)
ink = "#19384c"
fig.text(.04,.90,"Front-leg torque after steering ends",color=ink,weight="bold",fontsize=16)
fig.text(.04,.825,"129 paired turns   /   16 histories   /   Median and 95% history bootstrap interval",color=ink)
y = np.arange(5)[::-1]
ax.axvline(0,color=ink,lw=1)
for centre,label,c,offset,mark in [("weighted","Force-weighted centre","#007f79",.13,"o"),
                                  ("mean","Simple centre","#b2522b",-.13,"s")]:
    d = g[g.centre==centre].set_index("term").loc[["force","location","unmatched","residual","total"]]
    ax.errorbar(d["median"],y+offset,xerr=[d["median"]-d.low,d.high-d["median"]],
                fmt=mark,color=c,capsize=3,lw=2,label=label,ms=5)
ax.set_yticks(y,["Sideways force","Contact location","Unmatched stance","Within-foot residual","Total lateral moment"])
ax.spines[:].set_visible(False)
ax.tick_params(length=0,colors=ink,pad=6)
ax.set_xlim(-.025,.075)
ax.grid(axis="x",alpha=.22)
ax.set_xlabel("Change in torque (body weight × mm)    → rightward",color=ink)
fig.legend(loc="lower center",frameon=False,ncol=2,fontsize=9)
fig.savefig(base+"comparison.png",dpi=145)
