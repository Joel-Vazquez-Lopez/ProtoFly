"""A82. Nested heading thresholds on the same recorded inputs."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from transfer_figure import INK, TEAL, ORANGE, GRAY, clean

base = "docs/phase2-a82-"
d = pd.read_csv(base+"epochs.csv")
fig,axes = plt.subplots(1,2,figsize=(11,4.6))
fig.subplots_adjust(left=.18,right=.98,top=.75,bottom=.22,wspace=.16)
fig.text(.04,.91,"How many turns lasted?",color=INK,size=18,weight="bold")
fig.text(.04,.83,"Same 16 development histories. Each stricter threshold counts a subset of the previous one.",color=INK)
order = ["guard","boost","feedback","memory"]
for ax,side,title in zip(axes,[1,-1],["Left  /  67 reversals","Right  /  68 reversals"]):
    t = d[d.side==side].groupby("mode")[["correct","robust","sustained"]].sum().loc[order]
    for j,(k,color,label) in enumerate(zip(t.columns,[GRAY,TEAL,INK],["Correct sign","At least 0.05 rad","Sustained through final 3 samples"])):
        y = np.arange(4)+(j-1)*.25
        ax.barh(y,t[k],height=.21,color=color,label=label)
        for pos,n in zip(y,t[k]):
            ax.text(n+.6,pos,str(n),va="center",fontsize=8,color=color)
    ax.set(yticks=np.arange(4),yticklabels=["Restart guard","Always boost¹","Yaw feedback","Motor memory"] if side==1 else [],
           xlim=(0,71),ylim=(3.55,-.55),xticks=[0,20,40,60])
    ax.set_title(title,loc="left",color=INK,fontsize=11)
    clean(ax)
    ax.grid(axis="y",visible=False)
    ax.grid(axis="x",color="#e6edef")
fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",bbox_to_anchor=(.5,.07),ncol=3,frameon=False)
fig.text(.04,.035,"¹ Boost in every eligible window. All counts include any turns after a balance loss.",size=9,color=INK)
fig.savefig(base+"turns.png",dpi=150,bbox_inches="tight")
