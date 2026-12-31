"""A59. Compare the same walking burst under the three mechanical rules."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from stance import BASE


def render():
    original = pd.read_csv("docs/phase2-a58-a56-detail.csv")
    fig,ax = plt.subplots(figsize=(10,5.3))
    fig.subplots_adjust(left=.10,right=.965,top=.75,bottom=.22)
    ink = "#172F46"
    fig.text(.055,.907,"Smoother commands did not prevent the fall",fontsize=19,weight="bold",color=ink)
    fig.text(.055,.84,"History 657014   ·   The shaded interval shows the 100 ms walking burst. Negative values indicate inversion.",color=ink,fontsize=10)
    ax.axvspan(1.55,1.65,color="#e1edf9")
    ax.axvline(1.60,color="#67778c",ls="--",lw=1)
    ax.axhline(0,color="#67778c",lw=1)
    ax.plot(original.time,original.up,label="Original A56",color="#485f78",lw=2)
    with np.load(BASE+"body.npz") as f:
        for mode,c in [("blend","#00776C"),("ramp","#BD472B")]:
            ax.plot(np.arange(1,12001)/1000,f["657014_"+mode+"_up"],color=c,lw=2,label=mode.title())
    ax.set(xlim=(1.48,1.82),ylim=(-1.1,1.1),xlabel="Time (s)",ylabel="Thorax upright component")
    ax.text(1.598,-.9,"Steering reset",ha="right",color=ink,fontsize=9)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,colors=ink,pad=6)
    ax.legend(loc="upper center",bbox_to_anchor=(.5,-.21),frameon=False,ncol=3)
    fig.savefig(BASE+"balance.png",dpi=150)
    plt.close(fig)


if __name__=="__main__":
    render()
