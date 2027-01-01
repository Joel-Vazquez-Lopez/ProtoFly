"""Show A107 median paired effects and their whole-history intervals."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from steering_cross import BASE


def draw():
    stats = pd.read_csv(BASE+"stats.csv")
    keys = ["state","fade","state_minus_fade","interaction"]
    labels = ["Prior physical state","Final steering fade","State minus fade","Interaction"]
    ink = "#19384c"
    fig,ax = plt.subplots(figsize=(10.5,5.4))
    fig.subplots_adjust(left=.23,right=.95,top=.72,bottom=.22)
    fig.text(.045,.9,"What carries rightward rotation into the next step?",size=18,weight="bold",color=ink)
    fig.text(.045,.82,"Dots show median paired effects across 129 turns. Lines show 95% intervals from resampling entire histories.",size=10,color=ink)
    ax.axvline(0,color=ink,ls="--",lw=1)
    for mode,color,offset,label in [("exact","#097d79",-.13,"Exact switch"),("smooth","#ba5022",.13,"10 ms transition")]:
        d = stats.loc[stats["mode"]==mode].set_index("metric").loc[keys]
        y = np.arange(4)+offset
        ax.hlines(y,np.degrees(d.low),np.degrees(d.high),color=color,lw=2.2)
        ax.scatter(np.degrees(d["median"]),y,color=color,s=52,label=label,zorder=3)
    ax.set_yticks(range(4),labels)
    ax.set_ylim(3.55,-.55)
    ax.tick_params(length=0,pad=7,colors=ink)
    ax.set_xlabel("Change in rightward rotation after the fade (degrees)",labelpad=9,color=ink)
    ax.grid(axis="x",color="#dce4e8",lw=.75)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.legend(loc="lower center",bbox_to_anchor=(.5,1.0),ncol=2,frameon=False)
    fig.text(.045,.045,"A positive interaction means the fade produced more rightward rotation from an inherited state than from a neutral one.",size=9,color=ink)
    fig.savefig(BASE+"comparison.png",dpi=135)
    plt.close(fig)


if __name__=="__main__":
    draw()
