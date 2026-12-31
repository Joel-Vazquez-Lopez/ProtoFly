"""A100. Simultaneous cancellation and signed early impulses for each reversal."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from transfer_figure import TEAL, ORANGE, INK, GRAY
from yaw_torque import BASE


def draw():
    turns = pd.read_csv(BASE+"turns.csv")
    fig,axes = plt.subplots(1,2,figsize=(11.5,5.3))
    fig.subplots_adjust(left=.14,right=.97,top=.75,bottom=.23,wspace=.31)
    fig.text(.04,.92,"How do the legs combine their turning forces?",fontsize=18,color=INK,weight="bold")
    fig.text(.04,.84,"Each dot is one reversal. Dark lines show group medians. Positive early impulse points toward the requested turn.",color=INK,fontsize=10)
    rng = np.random.default_rng(610000)
    groups = [(1,True),(1,False),(-1,True),(-1,False)]
    for ax,k,title in zip(axes,["all_cancellation","early_drive"],["Simultaneous cancellation","Net impulse in the first 100 ms"]):
        for j,(side,correct) in enumerate(groups):
            x = 100*turns[(turns.side==side)&(turns.correct==correct)][k].dropna()
            ax.scatter(x,j+rng.uniform(-.21,.21,len(x)),s=21,alpha=.7,color=TEAL if correct else ORANGE,edgecolors="none")
            ax.vlines(x.median(),j-.31,j+.31,color=INK,lw=2.3)
        ax.axhline(1.5,color="#d8e1e6",lw=1)
        ax.set(yticks=np.arange(4),yticklabels=["Left correct","Left miss","Right correct","Right miss"] if ax==axes[0] else [],
               ylim=(3.55,-.55),xlabel="Percent of gross leg impulse")
        ax.set_title(title,loc="left",color=INK,fontsize=12)
        ax.spines[["top","right","left"]].set_visible(False)
        ax.tick_params(axis="y",length=0)
        ax.grid(axis="x",color="#e1e7eb",lw=.6)
        ax.set_axisbelow(True)
    axes[1].axvline(0,color=GRAY,lw=.8,ls="--")
    fig.text(.04,.05,"Cancellation is measured at each physics tick. Later braking is counted separately from forces opposing one another at the same time.",size=9,color=INK)
    fig.savefig(BASE+"comparison.png",dpi=145,bbox_inches="tight")
    plt.close(fig)


if __name__=="__main__":
    draw()
