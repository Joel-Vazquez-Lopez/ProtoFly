"""A52. All paired forward measurements and directional errors."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE = "docs/phase2-a52-"
ink,teal,red,gray = "#172F46","#00776C","#BD472B","#7C8FA2"


def render():
    d = pd.read_csv(BASE+"summary.csv")
    a,b = [d[d["mode"]==mode].reset_index(drop=True) for mode in ("original_gate","memoryless")]
    pd.testing.assert_frame_equal(a[["seed","sequence"]],b[["seed","sequence"]])
    y = np.arange(16)
    fig,(ax,bx) = plt.subplots(1,2,figsize=(11,6.6),gridspec_kw={"width_ratios":[1.25,1]})
    fig.subplots_adjust(left=.145,right=.96,top=.75,bottom=.16,wspace=.18)
    fig.text(.055,.91,"A52   |   Walking memory and physical steering",color=ink,weight="bold",fontsize=19)
    fig.text(.055,.853,"Each row replays the same neural commands twice. The second group reverses the odour sequence.",color=ink,fontsize=11)
    for p in (ax,bx):
        p.set_ylim(15.65,-.65)
        p.set_yticks(y)
        p.set_axisbelow(True)
        p.grid(axis="x",color="#e2e8ed")
        p.axhline(7.5,color="#9baab8",lw=.9)
        p.spines[:].set_visible(False)
        p.tick_params(length=0,colors=ink,labelsize=9,pad=6)
    ax.set_yticklabels([f"{s.upper()}   {n}" for s,n in zip(a.sequence,a.seed)])
    ax.set_title("Forward progress during strong odour",loc="left",weight="bold",color=ink,pad=14)
    ax.set_xlim(0,15.5)
    ax.hlines(y,b.strong_forward,a.strong_forward,color="#aab9c5",lw=1.6)
    ax.scatter(b.strong_forward,y,c=gray,s=29,label="Memoryless",zorder=3)
    ax.scatter(a.strong_forward,y,c=teal,s=34,label="Original gate",zorder=3)
    ax.set_xlabel("Progress along body heading (mm)",color=ink)
    ax.legend(loc="upper left",bbox_to_anchor=(0,-.14),frameon=False,ncol=2,fontsize=9)
    bx.set_yticklabels([])
    bx.set_title("Turn in requested direction",loc="left",weight="bold",color=ink,pad=14)
    left = np.degrees(np.where(a.left_first,a.yaw_first,a.yaw_second))
    right = -np.degrees(np.where(a.left_first,a.yaw_second,a.yaw_first))
    bx.axvspan(-23,0,color="#fff1eb")
    bx.axvline(0,color=ink,lw=.8)
    bx.set_xlim(-23,82)
    bx.scatter(left,y-.12,c=teal,s=28,label="Left cue")
    bx.scatter(right,y+.12,c=np.where(right<=0,red,ink),s=32,marker="D",label="Right cue")
    bx.set_xlabel("Original gate, degrees (negative = wrong way)",color=ink)
    bx.legend(loc="upper left",bbox_to_anchor=(0,-.14),frameon=False,ncol=2,fontsize=9)
    fig.savefig(BASE+"movement.png",dpi=145)
    plt.close(fig)


if __name__=="__main__":
    render()
