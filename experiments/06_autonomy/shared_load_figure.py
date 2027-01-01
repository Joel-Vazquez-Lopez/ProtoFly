"""Replot A115 effects from the paired table and bootstrap summaries."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

base = "docs/phase2-a115-"
g = pd.read_csv(base+"gates.csv").set_index("arm")
coord = pd.read_csv(base+"coordination.csv").iloc[0]
p = pd.read_csv(base+"pairs.csv").pivot(index=["seed","epoch"],columns="arm",values="yaw")
p["difference"] = p.shared-p.local
h = np.degrees(p.groupby(level="seed").median())
ink = "#19384c"
fig,ax = plt.subplots(figsize=(9,4.6))
fig.subplots_adjust(left=.245,bottom=.24,top=.75,right=.95)
fig.text(.04,.90,"Does sharing front-leg forces reduce rightward drift?",weight="bold",color=ink,fontsize=15)
fig.text(.04,.818,"129 matched turns across 16 histories   /   Positive values mean less drift",color=ink)
ax.axvline(0,color=ink,lw=1)
ax.vlines(np.degrees(.05),.55,2.38,ls="--",color=ink,lw=1.2)
for i,(key,color) in enumerate([("shared","#007f79"),("local","#b2522b"),("difference",ink)]):
    row = coord if i==2 else g.loc[key]
    m = np.degrees(row.advantage if i==2 else row.reduction)
    lo,hi = np.degrees([row.low,row.high])
    ax.scatter(h[key],2-i+np.linspace(.1,.34,len(h)),s=17,alpha=.42,color=color,edgecolor="none")
    ax.errorbar(m,2-i-.09,xerr=[[m-lo],[hi-m]],color=color,fmt="D",ms=6,lw=2,capsize=4)
ax.set_yticks([2,1,0],["Shared vs sham","Local vs sham","Shared vs local"])
ax.set_ylim(-.45,2.5)
ax.set_xlabel("Paired drift reduction (degrees)",color=ink,labelpad=9)
ax.spines[:].set_visible(False)
ax.tick_params(length=0,colors=ink,pad=7)
ax.grid(axis="x",alpha=.16)
fig.text(.04,.055,"Dots show history medians. Diamonds show pooled medians with 97.5% intervals. Dashed line = 2.86° target.",color=ink,fontsize=9)
fig.savefig(base+"comparison.png",dpi=145)
