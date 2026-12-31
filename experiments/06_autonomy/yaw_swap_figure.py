"""Reproduce the A95 effect comparison and A96 recording-level screen."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from transfer_figure import TEAL, ORANGE, INK, GRAY
from yaw_swap import BASE
from leg_context import BASE as LEGS_BASE, LEGS, METRICS


def effects():
    d = pd.read_csv(BASE+"turns.csv")
    c = pd.read_csv(BASE+"comparison.csv")
    fig,(a,b) = plt.subplots(1,2,figsize=(11.6,5.6))
    fig.subplots_adjust(left=.085,right=.97,top=.75,bottom=.2,wspace=.31)
    fig.text(.04,.91,"How much does the initial turning rate matter?",color=INK,fontsize=18,weight="bold")
    fig.text(.04,.84,"Each dot represents one of 336 swaps. Angles are absolute changes from the unchanged control.",color=INK,fontsize=10)
    for side,color,label in [(1,TEAL,"Left cue"),(-1,ORANGE,"Right cue")]:
        g = d[d.side==side]
        a.scatter(g.rate_change,g.delta.abs(),s=17,alpha=.58,color=color,edgecolors="none",label=label)
        h = c[c.side==side]
        b.scatter(h.translation,h.rotation,s=17,alpha=.58,color=color,edgecolors="none")
    a.set(xlabel="Initial heading-rate change (rad/s)",ylabel="Absolute turn change (rad)",xlim=(0,None),ylim=(0,None))
    a.set_title("Rotation swaps",loc="left",color=INK,fontsize=12)
    b.set_title("Same checkpoints in A93 and A95",loc="left",color=INK,fontsize=12)
    lim = max(.058,1.08*c[["translation","rotation"]].max().max())
    b.plot([0,lim],[0,lim],ls=":",color=GRAY)
    b.set(xlabel="Effect of swapping translation (rad)",ylabel="Effect of swapping rotation (rad)",xlim=(0,lim),ylim=(0,lim))
    a.legend(frameon=False,fontsize=9)
    for ax in (a,b):
        ax.spines[["top","right"]].set_visible(False)
        ax.axhline(.05,color=GRAY,lw=1,ls="--")
    fig.text(.04,.04,"Dashed lines mark 0.05 rad. Above the diagonal, the rotation swap changed steering more than the translation swap.",color=INK,fontsize=9)
    fig.savefig(BASE+"comparison.png",dpi=145,bbox_inches="tight")
    plt.close(fig)


def legs():
    t = pd.read_csv(LEGS_BASE+"summary.csv").set_index(["leg","measure"])
    fig,axes = plt.subplots(1,2,figsize=(11.6,5.3))
    fig.subplots_adjust(left=.12,right=.97,top=.7,bottom=.18,wspace=.2)
    fig.text(.04,.91,"Which leg measures track larger steering differences?",color=INK,fontsize=17,weight="bold")
    fig.text(.04,.83,"Each cell counts recordings with a higher value in the large-gap group, out of recordings with both groups.",color=INK,fontsize=10)
    for j,(ax,num,den,title) in enumerate(zip(axes,["positive","unique_positive"],["informative","unique_n"],["All 168 pairs","One pair per target turn"])):
        ax.set_title(title,fontsize=12,color=INK,loc="left")
        ax.set(xticks=range(4),xticklabels=["Joint angle","Joint rate","Contact","Foot speed¹"],yticks=range(6),
               yticklabels=[] if j else ["Left front","Left middle","Left hind","Right front","Right middle","Right hind"],
               xlim=(-.5,3.5),ylim=(5.5,-.5))
        for y,leg in enumerate(LEGS):
            for x,metric in enumerate(METRICS):
                r = t.loc[leg,metric]
                n,m = int(r[num]),int(r[den])
                color = TEAL if r.passed else INK
                ax.add_patch(plt.Rectangle((x-.48,y-.47),.96,.94,fc=color,alpha=.05+.87*(n/m if m else 0)))
                ax.text(x,y,f"{n}/{m}",ha="center",va="center",color="white" if m and n/m>.56 else INK)
        ax.tick_params(length=0,labelsize=9)
        for spine in ax.spines.values():
            spine.set_visible(False)
    fig.text(.04,.048,"Teal indicates a measure passing all criteria. ¹ Difference in mean contact-point velocity with that foot grounded in both states.",fontsize=9,color=INK)
    fig.savefig(LEGS_BASE+"screen.png",dpi=145,bbox_inches="tight")
    plt.close(fig)


if __name__=="__main__":
    effects()
    legs()
