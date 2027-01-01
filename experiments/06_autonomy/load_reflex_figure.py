"""Replot A114 from published tables."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

base = "docs/phase2-a114-"
g = pd.read_csv(base+"gates.csv").set_index("arm")
s = pd.read_csv(base+"steering.csv")
ink,teal,rust = "#19384c","#007f79","#b2522b"
fig,axes = plt.subplots(1,3,figsize=(11,4.2))
fig.subplots_adjust(left=.075,right=.98,top=.68,bottom=.22,wspace=.35)
fig.text(.03,.89,"Does yielding to sideways load improve control?",weight="bold",color=ink,fontsize=17)
fig.text(.03,.80,"16 development histories    /    129 drift comparisons    /    135 odour reversals",color=ink)
for ax,title in zip(axes,["Load reduction (body weights)","Drift reduction (degrees)","Correct turns (%)"]):
    ax.set_title(title,color=ink,fontsize=10,weight="bold",pad=10)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,colors=ink,pad=5)
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.22)
    ax.set_xlim(-.5,1.5)
axes[0].axhline(.01,color=ink,ls="--",lw=1)
axes[1].axhline(np.degrees(.05),color=ink,ls="--",lw=1)
axes[2].axhline(75,color=ink,ls="--",lw=1)
for ax in axes[:2]:
    ax.axhline(0,color=ink,lw=.8)
for i,(arm,c) in enumerate([("yield",teal),("reverse",rust)]):
    row = g.loc[arm]
    axes[0].bar(np.arange(2)+(i-.5)*.32,[row.N_load,row.H_load],.3,color=c,label=arm.title())
    axes[1].errorbar(i,np.degrees(row.reduction),
                     yerr=np.degrees([[row.reduction-row.low],[row.high-row.reduction]]),
                     fmt="o",ms=7,lw=2,capsize=5,color=c)
    d = s[s.arm==arm].set_index("side").loc[[1,-1]]
    axes[2].bar(np.arange(2)+i*.24,100*d.correct/d.turns,.22,color=c)
axes[2].bar(np.arange(2)-.24,100*d.sham/d.turns,.22,color=ink,label="Sham")
axes[2].set_ylim(0,105)
for ax,labels in zip(axes,[["Neutral","Previously steered"],["Yield","Reverse"],["Left","Right"]]):
    ax.set_xticks([0,1],labels)
fig.legend(loc="lower left",bbox_to_anchor=(.03,.012),frameon=False,ncol=3,fontsize=9)
fig.text(.45,.065,"Dashed lines show thresholds. Drift bars show 97.5% intervals.",fontsize=9,color=ink)
fig.savefig(base+"comparison.png",dpi=145)
