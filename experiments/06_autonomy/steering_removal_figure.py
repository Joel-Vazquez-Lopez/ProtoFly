"""Show every missed turn and its matched zero-steering branch."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from steering_removal import BASE


def draw(fade=False):
    base = BASE.replace("104","105") if fade else BASE
    t = pd.read_csv(base+"turns.csv")
    d = t[~t.correct]
    ink,blue,orange = "#19384c","#007f79","#bf5528"
    fig,axes = plt.subplots(1,2,figsize=(11,6),sharex=True)
    fig.subplots_adjust(left=.12,right=.97,top=.75,bottom=.18,wspace=.36)
    fig.text(.04,.91,"What did steering contribute on missed turns?",color=ink,size=19,weight="bold")
    method = "50 ms fade" if fade else "immediate removal"
    fig.text(.04,.845,f"Each pair starts from the same body state. Open circles show {method}. Filled circles show the original turn.",color=ink,size=10)
    for ax,side,title in zip(axes,[1,-1],["Left cues","Right cues"]):
        g = d[d.side==side].sort_values("effect",ascending=False)
        y = np.arange(len(g))
        colors = np.where(g.effect.abs()<1e-8,"#78838b",np.where(g.effect>0,blue,orange))
        ax.axvline(0,color=ink,ls="--",lw=1)
        ax.hlines(y,g.zero,g.original,color=colors,lw=2)
        ax.scatter(g.zero,y,facecolors="white",edgecolors=colors,s=55,lw=1.6,zorder=3)
        ax.scatter(g.original,y,c=colors,s=30,zorder=4)
        ax.set_yticks(y,[f"{r.seed-657000:02d} / {r.epoch}" for r in g.itertuples()])
        ax.set_ylim(len(g)-.4,-.6)
        ax.set_title(title,loc="left",weight="bold",color=ink)
        ax.spines[:].set_visible(False)
        ax.grid(axis="x",color="#dae3e6",lw=.6)
        ax.set_axisbelow(True)
        ax.tick_params(length=0,colors=ink,labelsize=9,pad=5)
        ax.set_xlabel("Heading change toward cue (radians)",color=ink,labelpad=9)
    fig.text(.04,.045,"Rows show history / reversal. Teal indicates benefit, orange harm and grey no change. Negative angles point away from the cue.",size=9,color=ink)
    fig.savefig(base+"comparison.png",dpi=135)
    plt.close(fig)


if __name__=="__main__":
    draw()
    draw(True)
