"""Reproduce the restart and validation figures from the public evidence."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path

BASE = "docs/phase2-a"
INK, TEAL, ORANGE, GRAY = "#19384e", "#04756c", "#b65127", "#7b93a1"


def clean(a):
    a.spines[["top","right"]].set_visible(False)
    a.set_axisbelow(True)
    a.grid(axis="y",color="#e6edef")


def restart():
    fig,axes = plt.subplots(1,2,figsize=(11,4.7))
    fig.subplots_adjust(left=.085,right=.97,bottom=.22,top=.75,wspace=.3)
    fig.text(.085,.91,"Restart in history 657014",size=18,color=INK,weight="bold")
    fig.text(.085,.84,"Same recorded brain activity. The guard changes how quickly the legs take up the steering command.",color=INK)
    for mode,color,label in [("pause",ORANGE,"10 ms ramp"),("guard",TEAL,"Selective 50 ms ramp")]:
        with np.load(BASE+"72-"+mode+".npz") as f:
            k = f"657014_{mode}_"
            event = np.flatnonzero(f[k+"restarts"][:,0]==1550)[0]
            cmd = f[k+"ramps"][event]
            if mode=="guard":
                axes[0].plot(np.arange(1,501)/10,cmd[:,0],ls=":",color=GRAY,lw=2,label="Filtered command")
            axes[0].plot(np.arange(1,501)/10,cmd[:,1],lw=2,color=color,label=label)
            axes[1].plot(np.arange(-10,111),f[k+"up"][1539:1660],lw=2,color=color)
    axes[0].set(xlabel="Time after restart (ms)",ylabel="Applied turn",title="First 50 ms of steering")
    axes[1].set(xlabel="Time after restart (ms)",ylabel="Vertical component of thorax up",title="Body orientation")
    axes[1].axhline(.8,color=INK,ls="--",lw=1)
    axes[1].text(103,.67,"Balance limit",ha="right",color=INK,size=9)
    for a in axes:
        clean(a)
    fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",ncol=3,frameon=False)
    fig.savefig(BASE+"72-restart.png",dpi=165,bbox_inches="tight")
    plt.close(fig)


def comparison():
    h = pd.read_csv(BASE+"75-histories.csv")
    p = h.pivot(index="seed",columns="mode",values="mean_reversal")
    fig,(a,b) = plt.subplots(1,2,figsize=(11,5.4),gridspec_kw={"width_ratios":[1,1.3]})
    fig.subplots_adjust(left=.10,right=.965,bottom=.19,top=.76,wspace=.38)
    fig.text(.065,.92,"Fresh histories   /   Original and guarded walking",size=17,color=INK,weight="bold")
    fig.text(.065,.84,"Each row on the right pairs two body replays of the same independent brain recording.",color=INK)
    keys = ["upright","upright_pause","recovery","initial","timely","full"]
    y = np.arange(len(keys))
    for mode,offset,color,label in [("original",-.18,INK,"Original"),("guard",.18,TEAL,"Guard + pause")]:
        v = h[h["mode"]==mode][keys].sum()
        a.barh(y+offset,v,.33,color=color,label=label)
        for i,n in enumerate(v):
            a.text(n+.2,i+offset,str(n),va="center",color=color,size=9)
    a.set(yticks=y,yticklabels=["Upright","Upright pause","Recovery","Initial turn","Timely","Full pass"],
          xlabel="Histories passing",xticks=[0,4,8,12,16],xlim=(0,17.6),ylim=(5.6,-.6))
    for i,(_,r) in enumerate(p.iterrows()):
        x,z = 100*r.original,100*r.guard
        b.plot([x,z],[i,i],lw=1.5,color=GRAY)
        b.scatter(x,i,s=52,facecolor="white",edgecolor=INK,lw=1.5,zorder=3)
        b.scatter(z,i,s=16,color=TEAL,zorder=4)
    b.set(yticks=range(len(p)),yticklabels=p.index.astype(str),ylim=(len(p)-.4,-.6),xlim=(-2,102),
          xlabel="Correct reversals within history (%)")
    b.tick_params(axis="y",labelsize=8)
    for ax in (a,b):
        clean(ax)
    fig.legend(*a.get_legend_handles_labels(),loc="lower center",ncol=2,frameon=False)
    fig.savefig(BASE+"75-comparison.png",dpi=165,bbox_inches="tight")
    plt.close(fig)


if __name__=="__main__":
    restart()
    if Path(BASE+"75-histories.csv").exists():
        comparison()
