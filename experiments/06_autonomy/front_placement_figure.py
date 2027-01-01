"""Show A111's achieved shifts and paired drift reductions for all fixed arms."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from front_placement_report import BASE, ACTIVE


def draw():
    d = pd.read_csv(BASE+"delivery.csv")
    g = pd.read_csv(BASE+"gates.csv").set_index("arm").loc[ACTIVE]
    ink,teal,rust = "#19384c","#007f79","#b2522b"
    fig,(ax,bx) = plt.subplots(1,2,figsize=(11,5.6),sharey=True)
    fig.subplots_adjust(left=.18,right=.96,top=.72,bottom=.22,wspace=.17)
    fig.text(.045,.91,"Did moving the front feet reduce drift?",size=19,weight="bold",color=ink)
    fig.text(.045,.838,"Left, actual tip movement in the requested direction. Right, positive values mean less excess rightward rotation.",size=10,color=ink)
    ax.set_title("Median foot displacement",loc="left",weight="bold",size=12,color=ink)
    bx.set_title("Median reduction in drift gap",loc="left",weight="bold",size=12,color=ink)
    y = np.arange(len(g))
    for k,(key,name,col) in enumerate([("swing","Late swing",teal),("contact","Contact (right foot only)",rust)]):
        for j,arm in enumerate(ACTIVE):
            vals = d[d.arm==arm][key].to_numpy()*1000
            ax.scatter(vals,j+(k-.5)*.24+np.linspace(-.065,.065,len(vals)),s=29,c=col,label=name if j==0 else None)
    ax.set_yticks(y,["Wider","Narrower","Both left","Both right"])
    ax.legend(loc="lower center",bbox_to_anchor=(.5,-.35),ncol=2,frameon=False,fontsize=9)
    bx.hlines(y,np.degrees(g.low),np.degrees(g.high),color=teal,lw=2.2)
    bx.scatter(np.degrees(g.reduction),y,color=teal,s=48,zorder=3)
    bx.axvline(np.degrees(.05),ls="--",color=rust,lw=1.5)
    ax.set_xlabel("Micrometres",labelpad=9,color=ink)
    bx.set_xlabel("Degrees",labelpad=9,color=ink)
    for panel in [ax,bx]:
        panel.axvline(0,color=ink,lw=1)
        panel.set_ylim(3.55,-.55)
        panel.tick_params(length=0,pad=7,colors=ink)
        panel.grid(axis="x",color="#dce4e8",lw=.7)
        panel.set_axisbelow(True)
        panel.spines[:].set_visible(False)
    fig.text(.045,.023,"Left foot had no contact by 70 ms. Dots separate legs and histories. Intervals use 98.75% history resampling. Dashed line marks the 0.05 rad goal.",size=9,color=ink)
    fig.savefig(BASE+"comparison.png",dpi=135)
    plt.close(fig)


if __name__=="__main__":
    draw()
