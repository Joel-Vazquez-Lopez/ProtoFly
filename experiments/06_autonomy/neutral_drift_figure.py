"""A106. Show sustained rotation and each history's paired effect."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from neutral_drift import BASE


def draw():
    ink,teal,orange = "#19384c","#007f79","#bf5528"
    fig,(ax,bx) = plt.subplots(1,2,figsize=(11,5.6),gridspec_kw={"width_ratios":[1.25,1]})
    fig.subplots_adjust(left=.085,right=.97,top=.75,bottom=.2,wspace=.31)
    fig.text(.04,.91,"Does the fly turn right without steering?",size=19,weight="bold",color=ink)
    fig.text(.04,.84,"Positive angles point right. The left panel starts after one second of settling. The right panel uses matched walking and pause schedules.",size=10,color=ink)
    with np.load(BASE+"body.npz") as f:
        for key,label,color in [("657001_continuous","Original tripod first",teal),
                                ("657002_opposite","Opposite tripod first",orange)]:
            a = np.unwrap(f[key+"_poses"][:,5])[20:]
            ax.plot(np.arange(len(a))*.05,a[0]-a,label=label,color=color,lw=1.6)
    ax.legend(loc="best",frameon=False,fontsize=9)
    ax.set_title("Uninterrupted walking",loc="left",color=ink,weight="bold")
    ax.set_ylabel("Accumulated rightward rotation (rad)")
    ax.set_xlabel("Seconds after settling")
    ax.set_xlim(0,11)
    t = pd.read_csv(BASE+"histories.csv")
    bx.set_title("Effect of previous steering",loc="left",color=ink,weight="bold")
    bx.axvline(0,color=ink,ls="--",lw=1)
    y = np.arange(len(t))
    bx.barh(y,t.extra,color=np.where(t.extra>0,orange,teal),height=.64)
    bx.set_yticks(y,[f"{s-657000:02d}" for s in t.seed])
    bx.invert_yaxis()
    bx.set_ylabel("History")
    bx.set_xlabel("Median paired change (rad)")
    for panel in [ax,bx]:
        panel.spines[:].set_visible(False)
        panel.tick_params(colors=ink,length=0,pad=5,labelsize=9)
        panel.grid(axis="x" if panel==bx else "y",color="#dce4e8",lw=.7)
        panel.set_axisbelow(True)
    fig.text(.04,.05,"Each bar compares inherited and neutral starts after the fade. A positive bar means more rightward rotation after prior steering.",size=9,color=ink)
    fig.savefig(BASE+"comparison.png",dpi=135)
    plt.close(fig)


if __name__=="__main__":
    draw()
