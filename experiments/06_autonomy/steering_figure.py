"""A06–A10 measured onset, recurrent controls and lateral odour responses."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matched import groups,SEEDS

ink,teal,coral = "#19364b","#007d72","#c05328"
plt.rcParams.update({"text.color":ink,"axes.labelcolor":ink,"axes.titleweight":"bold",
                     "xtick.color":ink,"ytick.color":ink,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.edgecolor":"#BACAD1","font.size":10})


def render():
    fig,axes = plt.subplots(2,2,figsize=(11,7))
    fig.subplots_adjust(left=.09,right=.96,top=.81,bottom=.1,hspace=.59,wspace=.31)
    fig.text(.055,.923,"Where the steering signal changes sides",fontsize=21,weight="bold")
    fig.text(.055,.866,"Matched left and right walking drive   /   Positive values favour left   /   Two histories per condition")
    for seed,color in zip(SEEDS,[teal,coral]):
        with np.load(f"docs/phase2-a06-{seed}.npz") as f:
            a,b = [np.bincount(f["t"][f["root"]==r],minlength=100000) for r in groups(seed)["DNa02"][0][0]]
        axes[0,0].step(np.arange(1500)*.1,(a-b)[:1500].cumsum(),where="post",color=color,label=str(seed))
    axes[0,0].set(xlabel="Time since start (ms)",ylabel="Cumulative spike gap")
    axes[0,0].legend(frameon=False,loc="upper left")
    d = pd.read_csv("docs/phase2-a09-summary.csv")
    od = pd.read_csv("docs/phase2-a10-summary.csv")
    for ax,title in zip(axes.flat,["DNa02 fires first on the right","No odour after drive stops","Left antenna stimulated more","Right antenna stimulated more"]):
        ax.set_title(title,loc="left",pad=12)
        ax.axhline(0,color="#8799a6",lw=.8,zorder=0)
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#e7eef0")
    for ax,frame,labels in [(axes[0,1],d,["Intact","CB0564","Six types"]),
                             (axes[1,0],od[od.high=="left"],["Intact","Six types"]),
                             (axes[1,1],od[od.high=="right"],["Intact","Six types"])]:
        for i,(seed,color) in enumerate(zip(SEEDS,[teal,coral])):
            sub = frame[frame.seed==seed]
            values = sub.off_l-sub.off_r if ax==axes[0,1] else sub.left-sub.right
            ax.bar(np.arange(len(labels))+(i-.5)*.33,values,.3,color=color)
        ax.set_xticks(np.arange(len(labels)),labels)
        ax.set_ylabel("L − R spikes in 500 ms")
    high = max(5,abs(od.left-od.right).max()*1.15)
    for ax in axes[1]:
        ax.set_ylim(-high,high)
    fig.text(.09,.022,"CB0564 and Six types indicate direct inputs removed from DNa02 in diagnostic runs. No body was simulated.",fontsize=9)
    fig.savefig("docs/phase2-steering.png",dpi=140)


if __name__=="__main__":
    render()
