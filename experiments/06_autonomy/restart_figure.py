"""A38 distance from the thorax position at final odour offset."""
import matplotlib.pyplot as plt
import numpy as np
from restart import FRESH37,key
from recovery_figure import ink,teal,orange


def render():
    fig,axes = plt.subplots(1,2,figsize=(10,4.7),sharey=True)
    fig.subplots_adjust(left=.095,right=.96,top=.72,bottom=.2,wspace=.13)
    fig.text(.055,.89,"Walking resumed after odour withdrawal",weight="bold",fontsize=19,color=ink)
    fig.text(.055,.81,"Matched body replays   /   Both histories stopped before withdrawal. No new pulses followed.",color=ink)
    with np.load("docs/phase2-a38.npz") as f:
        for i,(ax,seed) in enumerate(zip(axes,FRESH37)):
            for gain,c,label in [(0,orange,"Unmodified"),(.25,teal,"Sensory adaptation")]:
                a = f[key(seed,gain)][70:,2:4]
                dist = np.linalg.norm(a-a[10],axis=1)
                ax.plot(np.arange(len(a))*.05-.5,dist,lw=2.3,color=c,label=label)
            ax.set_title(f"History {seed}",loc="left",color=ink,weight="bold",fontsize=11)
            ax.axvspan(-.5,0,color="#efe8db",zorder=-1)
            ax.set(xlim=(-.5,3),ylim=(-1.5,60),xticks=[0,1,2,3],xlabel="Seconds after withdrawal")
            ax.grid(axis="y",color="#e1e9ed")
            ax.spines[["top","right"]].set_visible(False)
            ax.spines[["left","bottom"]].set_color("#bacad1")
            ax.tick_params(colors=ink)
    axes[0].set_ylabel("Distance from offset position (mm)")
    axes[0].legend(loc="upper left",frameon=False,fontsize=9)
    fig.text(.095,.035,"Neither history passed every criterion. One missed the walking duration threshold and the other missed a steering sign.",fontsize=9,color=ink)
    fig.savefig("docs/phase2-restart.png",dpi=140)


if __name__=="__main__":
    render()
