"""One point per exposed reversal. A98 endpoint and contact reaction sensitivity."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from front_contact import BASE
from front_pulse import BASE as REF
from transfer_figure import TEAL, ORANGE, INK, GRAY


def draw():
    p = pd.read_csv(BASE+"pairs.csv")
    fig,axes = plt.subplots(1,2,figsize=(11.8,5.6))
    fig.subplots_adjust(left=.09,right=.965,top=.75,bottom=.25,wspace=.31)
    fig.text(.04,.91,"How sensitive is steering to each front leg?",color=INK,fontsize=18,weight="bold")
    fig.text(.04,.845,"One point per exposed turn. Above the diagonal, the right-front pulse had the larger effect.",color=INK,fontsize=10)
    for ax,k,title,unit in zip(axes,["effect","force"],["Change in final heading","Vertical contact reaction change"],["rad","body weights"]):
        lim = 1.08*max(p["lf_"+k].max(),p["rf_"+k].max())
        ax.plot([0,lim],[0,lim],ls="--",color=GRAY,lw=1)
        for group,label,color in [("left","Left only",ORANGE),("right","Right only",TEAL),
                                  ("both","Both",INK),("neither","Neither",GRAY)]:
            h = p[p.state==group]
            if len(h):
                ax.scatter(h["lf_"+k],h["rf_"+k],s=24,c=color,label=f"{label} ({len(h)})",alpha=.7,edgecolor="none")
        ax.set(xlabel=f"Left front ({unit})",ylabel=f"Right front ({unit})",xlim=(0,lim),ylim=(0,lim))
        ax.set_title(title,loc="left",fontsize=12,color=INK)
        ax.spines[["top","right"]].set_visible(False)
    fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",bbox_to_anchor=(.5,.087),ncol=4,frameon=False)
    fig.text(.04,.048,"Colour shows which front feet touched the ground at pulse onset. Magnitudes average both pulse signs. Forces include adhesion.",fontsize=9,color=INK)
    fig.savefig(REF+"comparison.png",dpi=145,bbox_inches="tight")
    plt.close(fig)


if __name__=="__main__":
    draw()
