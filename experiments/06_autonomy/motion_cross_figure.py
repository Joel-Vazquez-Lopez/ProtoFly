"""Plot whole-history intervals for motion and retained-state effects."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from motion_cross import BASE


def draw():
    stats = pd.read_csv(BASE+"stats.csv")
    gates = pd.read_csv(BASE+"gates.csv").set_index("timing")
    fig,axes = plt.subplots(1,2,figsize=(11,5.6),sharex=True,sharey=True)
    fig.subplots_adjust(left=.195,right=.96,top=.69,bottom=.24,wspace=.10)
    ink = "#19384c"
    fig.text(.04,.91,"Does the turn follow the motion or the body configuration?",size=17,weight="bold",color=ink)
    fig.text(.04,.84,"Each dot shows a median paired effect on rotation after steering ended. Lines give 95% intervals from resampling whole histories.",size=10,color=ink)
    keys = ["configuration","motion","difference","interaction"]
    labels = ["Configuration","Motion","Configuration\nminus motion","Interaction"]
    for ax,time,title in zip(axes,["early","late"],["Swap at reversal","Swap after 50 ms of walking"]):
        ax.axvline(0,color=ink,ls="--",lw=1)
        for group,color,offset,name in [("all","#107c79",-.14,"All pairs"),("clean","#b45121",.14,"Passed impact check")]:
            g = stats[(stats.timing==time)&(stats.panel==group)].set_index("metric")
            if g.empty:
                continue
            d = g.loc[keys]
            y = np.arange(len(keys))+offset
            ax.hlines(y,np.degrees(d.low),np.degrees(d.high),color=color,lw=2)
            ax.scatter(np.degrees(d["median"]),y,color=color,s=44,label=name,zorder=3)
        ax.set_yticks(range(4),labels)
        ax.set_ylim(3.55,-.55)
        ax.tick_params(length=0,pad=7,colors=ink)
        ax.set_title(title,size=12,color=ink,weight="bold",pad=12)
        ax.grid(axis="x",color="#dce4e8",lw=.75)
        ax.set_axisbelow(True)
        ax.spines[:].set_visible(False)
        ax.set_xlabel(f"{int(gates.loc[time,'clean'])} of 129 pairs passed the impact check",size=9,labelpad=10,color=ink)
    fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",bbox_to_anchor=(.51,.045),ncol=2,frameon=False)
    fig.text(.04,.025,"Angles in degrees. Positive values indicate more rightward rotation. Configuration includes retained contact and controller state.",size=9,color=ink)
    fig.savefig(BASE+"comparison.png",dpi=135)
    plt.close(fig)


if __name__=="__main__":
    draw()
