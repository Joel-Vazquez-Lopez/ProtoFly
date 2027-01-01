"""Show paired gap distributions for A109 at matched body starts."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from hold_balance import ARMS, BASE


def draw():
    turns = pd.read_csv(BASE+"turns.csv")
    stats = pd.read_csv(BASE+"stats.csv")
    stats = stats[stats.panel=="all"].set_index("metric")
    ink,teal,orange = "#19384c","#007f79","#bf5528"
    fig,(ax,bx) = plt.subplots(1,2,figsize=(11.5,5.6))
    fig.subplots_adjust(left=.16,right=.97,top=.72,bottom=.22,wspace=.57)
    fig.text(.04,.91,"What sustains the extra rightward rotation?",size=18,color=ink,weight="bold")
    fig.text(.04,.835,"The gap compares previously steered and neutral histories. Positive reductions mean the change narrowed that gap.",size=10,color=ink)
    ax.set_title("Drift gap on each turn",color=ink,weight="bold",loc="left",pad=12)
    bx.set_title("Median reduction in drift gap",color=ink,weight="bold",loc="left",pad=12)
    for a in (ax,bx):
        a.axvline(0,color=ink,lw=.8,ls="--")
        a.set_ylim(3.55,-.55)
        a.tick_params(length=0,pad=7,colors=ink)
        a.set_axisbelow(True)
        a.grid(axis="x",color="#dce4e8",lw=.7)
        a.spines[:].set_visible(False)
        a.set_xlabel("Degrees",color=ink,labelpad=9)
    rng = np.random.default_rng(709000)
    offsets = rng.uniform(-.24,.24,129)
    for j,key in enumerate(ARMS):
        x = np.degrees(turns.loc[turns.arm==key,"gap"])
        ax.scatter(x,j+offsets,s=10,color=teal,alpha=.4,edgecolors="none")
        ax.vlines(x.median(),j-.31,j+.31,color=ink,lw=3)
    ax.set_yticks(range(4),["Unchanged","Retarget holds","No corrections","Both changes"])
    for j,key in enumerate(("hold","balance","joint","interaction")):
        r = stats.loc[key]
        bx.hlines(j,np.degrees(r.low),np.degrees(r.high),color=orange,lw=2.5)
        bx.scatter(np.degrees(r["median"]),j,color=orange,s=48,zorder=3)
    bx.set_yticks(range(4),["Hold effect","Balance effect","Both changes","Interaction"])
    fig.text(.04,.05,"Left, 129 turns per condition with medians marked. Right, paired estimates and 95% intervals from resampling whole histories.",size=9,color=ink)
    fig.savefig(BASE+"comparison.png",dpi=135)
    plt.close(fig)


if __name__=="__main__":
    draw()
