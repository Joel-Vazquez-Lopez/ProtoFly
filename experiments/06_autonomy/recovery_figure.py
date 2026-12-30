"""Measured rates during A32 and candidate withdrawal runs."""
import numpy as np
import matplotlib.pyplot as plt
from recovery_report import bins
from recovery import BASE,HELD,SEEDS,groups,GE,BE,walk

ink,teal,orange = "#173449","#007269","#c04e22"


def render():
    plt.rcParams.update({"text.color":ink,"axes.labelcolor":ink,"axes.titleweight":"bold",
                         "xtick.color":ink,"ytick.color":ink,"axes.spines.top":False,
                         "axes.spines.right":False,"axes.edgecolor":"#bacad1","font.size":10})
    fig,ax = plt.subplots(5,1,figsize=(10,8),sharex=True)
    fig.subplots_adjust(left=.18,right=.94,bottom=.1,top=.81,hspace=.22)
    fig.text(.055,.923,"The walking circuit stays quiet after the odour ends",fontsize=19,weight="bold")
    fig.text(.055,.872,"Unmodified brain   /   Two histories   /   Shading marks odour exposure. Walking drive ended at 0.5 s.")
    for s,order,color in zip(HELD,SEEDS,[teal,orange]):
        with np.load(BASE+str(s)+".npz") as f:
            r,t,pooled = f["root"],f["t"],f["pooled"]
        series = [pooled]+[bins(t,r,ids) for ids in [GE,BE,groups(order)["DNg100"][0][0]]]
        for a,v in zip(ax[:4],series):
            a.step(np.arange(71)*.1,np.r_[v.reshape(-1,2).sum(1),v[-2:].sum()],where="post",color=color,lw=1.5,label=str(s))
        y = walk(series[-1]).astype(float)
        ax[-1].step(np.arange(141)*.05,np.r_[y,y[-1]],where="post",color=color,lw=2,ls="--" if s==HELD[1] else "-")
    for a,label in zip(ax,["Antennae","DNge054","DNbe003","DNg100","Walking gate"]):
        a.set_xlim(0,7)
        a.set_ylabel(label,rotation=0,ha="right",va="center",labelpad=20)
        a.axvspan(1.5,2.5,color="#ece6d8",zorder=-1)
        a.axvspan(3,4,color="#ece6d8",zorder=-1)
        a.axvline(4,color="#8d9cac",ls=":",lw=1)
        a.grid(axis="y",color="#e2ecef",lw=.6)
        a.set_ylim(bottom=-.05*a.get_ylim()[1])
    ax[0].legend(loc="upper right",frameon=False)
    ax[-1].set(yticks=[0,1],yticklabels=["off","on"],ylim=(-.15,1.15),xlabel="Time (s)")
    fig.text(.18,.024,"Spikes per 100 ms, summed across each population. The walking gate updates every 50 ms.",fontsize=9)
    fig.savefig("docs/phase2-recovery.png",dpi=140)


if __name__=="__main__":
    render()
