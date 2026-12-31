"""Show all nine original sign changes with the two matched branches."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from transfer_figure import TEAL, INK, ORANGE, GRAY


def draw():
    d = pd.read_csv("docs/phase2-a87-crossed.csv").query("change!=0").sort_values(["change","seed","epoch"])
    fig,axes = plt.subplots(1,2,figsize=(11,6),sharey=True,sharex=True)
    fig.subplots_adjust(left=.215,right=.965,top=.75,bottom=.22,wspace=.10)
    fig.text(.045,.92,"Same body state, different gait schedule",fontsize=18,weight="bold",color=INK)
    fig.text(.045,.85,"Each line connects two outcomes from one checkpoint. A positive angle is a turn toward the cue.",color=INK)
    y = np.arange(len(d))
    for ax,a,b,title in zip(axes,["aa","bb"],["ab","ba"],["Original walking history (A81)","Extra-step history (A83)"]):
        ax.axvspan(-2,0,color="#fdf2ea")
        ax.axvline(0,color=GRAY,lw=1)
        ax.hlines(y,d[a],d[b],color=GRAY,lw=1.5)
        ax.scatter(d[a],y,s=55,facecolor="white",edgecolor=INK,lw=1.6,label="Native phase",zorder=3)
        ax.scatter(d[b],y,s=26,marker="D",c=TEAL,label="Smooth phase shift",zorder=4)
        ax.set_title(title,fontsize=11,loc="left",color=INK)
        ax.axhline(5.5,color="#bed2da",lw=1)
        ax.spines[["left","top","right"]].set_visible(False)
        ax.tick_params(axis="y",length=0)
        ax.set_xlabel("Signed rotation (rad)")
    lim = np.ceil(d[["aa","ab","ba","bb"]].abs().max().max()*10+0.5)/10
    labels = [f"{r.seed}  /  {r.epoch}   {'L' if r.side==1 else 'R'}" for r in d.itertuples()]
    axes[0].set(yticks=y,yticklabels=labels,ylim=(8.6,-.6),xlim=(-lim,lim))
    fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",bbox_to_anchor=(.5,.04),ncol=2,frameon=False)
    fig.text(.045,.022,"Rows show recording, reversal and cue side. Six original losses are above the divider and three gains below.",size=9,color=INK)
    fig.savefig("docs/phase2-a87-comparison.png",dpi=145,bbox_inches="tight")


if __name__=="__main__":
    draw()
