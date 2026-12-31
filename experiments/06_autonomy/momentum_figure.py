"""Show reciprocal responses for every preselected A93 case."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from momentum_report import BASE
from transfer_figure import TEAL, ORANGE, INK, GRAY


def draw():
    d = pd.read_csv(BASE+"turns.csv")
    f = d[d.large].copy()
    f["ratio"] = f.residual/f.gap
    p = f.pivot(index=["seed","request","epoch"],columns="history",values="ratio")
    fig,(a,b) = plt.subplots(1,2,figsize=(11.6,5.3))
    fig.subplots_adjust(left=.09,right=.96,top=.74,bottom=.22,wspace=.31)
    fig.text(.045,.92,"Does a velocity swap reproduce the other turn?",color=INK,fontsize=18,weight="bold")
    fig.text(.045,.84,"Left shows the 60 large gaps. Right shows all 336 interventions, with one dot per direction of each swap.",color=INK,fontsize=10)
    a.fill_between([0,.5],0,.5,color="#c8e7df")
    for v in [.5,1.]:
        a.axvline(v,color=GRAY,lw=.8,ls="--")
        a.axhline(v,color=GRAY,lw=.8,ls="--")
    a.scatter(p.native,p["return"],color=TEAL,s=25,alpha=.65,edgecolors="none")
    lim = max(1.25,1.08*p.max().max())
    a.set(xlim=(0,lim),ylim=(0,lim),xlabel="Residual fraction on original history",
          ylabel="Residual fraction on returned history")
    a.set_title("Fraction of the yaw gap left after swapping",color=INK,fontsize=11,loc="left")
    for side,color,label in [(1,TEAL,"Left cue"),(-1,ORANGE,"Right cue")]:
        h = d[d.side==side]
        b.scatter(h.velocity_change,h.delta.abs(),s=16,color=color,alpha=.55,edgecolors="none",label=label)
    b.axhline(.05,color=GRAY,lw=.9,ls="--")
    b.set(xlabel="Horizontal velocity change (mm/s)",ylabel="Absolute turn change (rad)",ylim=(0,None),xlim=(0,None))
    b.set_title("Steering sensitivity across all comparisons",color=INK,fontsize=11,loc="left")
    b.legend(frameon=False,fontsize=9)
    for ax in (a,b):
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=9)
    fig.text(.045,.045,"Green area means both gaps shrank by at least half. A fraction of 1 means no reduction. Right dashed line marks 0.05 rad.",fontsize=9,color=INK)
    fig.savefig(BASE+"comparison.png",dpi=145,bbox_inches="tight")


if __name__=="__main__":
    draw()
