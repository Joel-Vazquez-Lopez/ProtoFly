"""One row per independent input recording, preserving within-history clustering."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from transfer_figure import INK, TEAL, ORANGE, GRAY
from carryover_report import BASE


def draw():
    d = pd.read_csv(BASE+"matched.csv")
    h = pd.read_csv(BASE+"histories.csv")
    fig,(a,b) = plt.subplots(1,2,figsize=(11,6),gridspec_kw={"width_ratios":[1.25,1]})
    fig.subplots_adjust(left=.1,right=.96,top=.76,bottom=.18,wspace=.32)
    fig.text(.04,.92,"How long does a gait change affect steering?",color=INK,fontsize=18,weight="bold")
    fig.text(.04,.845,"Later turns only. Both branches start from the same state and receive the same walking and steering commands.",color=INK,fontsize=10)
    y = np.arange(len(h))
    x = 100*h.large/h.turns
    a.barh(y,x,color=TEAL,height=.6)
    for i,(v,n,t) in enumerate(zip(x,h.large,h.turns)):
        a.text(v+1,i,f"{n}/{t}",va="center",fontsize=8,color=INK)
    a.axvline(20,color=INK,ls="--",lw=1)
    a.set(xlim=(0,115),xticks=[0,20,40,60,80,100],yticks=y,yticklabels=h.seed,
          xlabel="Turns with ≥0.05 rad change (%)",ylim=(len(h)-.45,-.55))
    a.set_title("After returning to the original phase",color=INK,loc="left",fontsize=11)
    a.tick_params(axis="y",labelsize=8)
    for lag,color,label in [(1,TEAL,"Next turn"),(2,ORANGE,"Second turn")]:
        g = d[d.lag==lag]
        b.scatter(g["return"]-g.before,g.keep-g.before,color=color,s=19,alpha=.64,edgecolors="none",label=label)
    b.axhline(0,color=GRAY,lw=.8)
    b.axvline(0,color=GRAY,lw=.8)
    b.axvspan(-.05,.05,color=GRAY,alpha=.12)
    b.set(xlabel="Returned phase minus native (rad)",ylabel="Kept phase minus native (rad)")
    b.set_title("Change in rotation toward the cue",color=INK,loc="left",fontsize=11)
    b.legend(frameon=False,fontsize=9)
    for ax in (a,b):
        ax.spines[["top","right"]].set_visible(False)
    fig.text(.04,.045,"Dashed line marks the pooled 20% criterion. Dots show paired observations. Some requests lead to the same later turn.",color=INK,fontsize=9)
    fig.savefig(BASE+"carryover.png",dpi=145,bbox_inches="tight")


if __name__=="__main__":
    draw()
