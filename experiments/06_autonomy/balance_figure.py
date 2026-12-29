"""Measured empty-air paths and held-out strong odour command contrast."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ink,teal,orange = "#152f46","#00776d","#b54a25"
plt.rcParams.update({"text.color":ink,"axes.labelcolor":ink,"axes.titleweight":"bold",
                     "xtick.color":ink,"ytick.color":ink,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.edgecolor":"#bacad1","font.size":10})


def render():
    fig,ax = plt.subplots(2,2,figsize=(10,8),gridspec_kw={"height_ratios":[1.45,1]})
    fig.subplots_adjust(left=.1,right=.95,top=.82,bottom=.12,wspace=.27,hspace=.53)
    fig.text(.055,.93,"Less circling in air, strong odour steering preserved",fontsize=19,weight="bold")
    fig.text(.055,.881,"Top panels show 60 seconds of movement at the same scale. Dots mark endpoints. Distances are in mm.")
    d = pd.read_csv("docs/phase2-a26-summary.csv")
    with np.load("docs/phase2-a03.npz") as ref,np.load("docs/phase2-a26.npz") as new:
        for i,name in enumerate(["withdraw","repeat"]):
            a = ax[0,i]
            a.set_title("Empty arena   /   "+str(620101+i),loc="left",pad=10)
            for x,c,l in [(new[name],teal,"Calibrated"),(ref[name+"_original"],orange,"Original")]:
                path = x[:,2:4]-x[0,2:4]
                a.plot(*path.T,color=c,lw=1.4,label=l)
                a.scatter(*path[-1],color=c,s=38,edgecolor="white",zorder=4)
                if c==teal:
                    mid = (path.min(0)+path.max(0))/2
                    a.set(xlim=(mid[0]-172,mid[0]+172),ylim=(mid[1]-135,mid[1]+135))
            a.set_aspect("equal")
            if i==0:
                a.legend(loc="lower right",framealpha=.93,fontsize=8)
    a = ax[1,0]
    a.set_title("Net rotations in one minute",loc="left",pad=10)
    for mode,c,shift in [("raw",orange,-.17),("adjusted",teal,.17)]:
        bars = a.bar(np.arange(2)+shift,d.loc[d["mode"]==mode,"turns"],width=.32,color=c)
        a.bar_label(bars,fmt="%.1f",padding=3)
    a.set(xticks=[0,1],xticklabels=["620101","620102"],ylim=(-7,23))
    a.axhline(0,color=ink,lw=.7)
    a = ax[1,1]
    a.set_title("Strong odour steering contrast",loc="left",pad=10)
    z = pd.read_csv("docs/phase2-a26-sensory.csv")
    w = pd.read_csv("docs/phase2-a25-summary.csv")
    strong = w[w.epoch=="strong"]
    raw = (strong.raw*strong.side).groupby(strong.seed).sum()
    ratio = z[z.kind=="strong"].groupby("seed").contrast_ratio.min()
    for x,c,shift in [(raw,orange,-.17),(raw*ratio,teal,.17)]:
        bars = a.bar(np.arange(2)+shift,x,width=.32,color=c)
        a.bar_label(bars,fmt="%.1f",padding=3)
    a.set(xticks=[0,1],xticklabels=["625001","625002"],ylim=(0,22))
    for a in ax.flat:
        a.grid(color="#e4ebee")
        a.set_axisbelow(True)
    fig.text(.06,.035,"Odour trials compare summed left-high and right-high commands under the less favourable trim. No body ran in those trials.",fontsize=9)
    fig.savefig("docs/phase2-balance.png",dpi=140)


if __name__=="__main__":
    render()
