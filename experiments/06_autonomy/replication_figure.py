"""Measured walking bouts, restart latency and steering signs in A39."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from replication import SEEDS

INK,TEAL,RED,PALE = "#142e43","#00756a","#bb4628","#edf1f4"


def render():
    a = pd.read_csv("docs/phase2-a39-summary.csv")
    w = pd.read_csv("docs/phase2-a40-windows.csv")
    a = a[a.gain>0].set_index("seed").loc[SEEDS]
    fig = plt.figure(figsize=(11,6.1))
    grid = fig.add_gridspec(1,3,width_ratios=[5,1.3,2.2],wspace=.14,left=.105,right=.965,top=.75,bottom=.22)
    fig.text(.055,.91,"Walking recovery and odour steering",color=INK,fontsize=20,weight="bold")
    fig.text(.055,.845,"Each pair shares the same external input. Grey indicates standing. Coloured bars show walking commands.",color=INK,fontsize=10)
    ax,delay,cues = [fig.add_subplot(g) for g in grid]
    for p,label in zip([ax,delay,cues],["Walking over seven seconds","Restart","Strong steering"]):
        p.set_title(label,fontsize=11,color=INK,pad=12,weight="bold")
        p.set_ylim(7.5,-.5)
        p.spines[:].set_visible(False)
        p.set_yticks([])
        p.set_xticks([])
        p.tick_params(length=0,labelcolor=INK)
    for i,seed in enumerate(SEEDS):
        for gain,c,dy in [(0,"#8294a6",-.18),(.25,TEAL,.18)]:
            v = w[(w.seed==seed)&(w.gain==gain)].walking.to_numpy().astype(int)
            ax.imshow(v[None,:],extent=(0,7,i+dy+.155,i+dy-.155),vmin=0,vmax=1,
                      aspect="auto",cmap=ListedColormap([PALE,c]),interpolation="nearest")
        row = a.loc[seed]
        label = "no stop" if row.before else (f"{int(row.first_bin)*50} ms" if row.first_bin>0 else "none")
        delay.text(.5,i,label,ha="center",va="center",color=TEAL if row.resumed else RED)
        for j,y in enumerate([row.left,row.right]):
            good = y>0 if j==0 else y<0
            cues.text(j,i,f"{y:+.1f}",color=TEAL if good else RED,weight="bold",ha="center",va="center")
    ax.set(yticks=np.arange(8),yticklabels=SEEDS,xticks=range(8),xlabel="Time (s)")
    for lo,hi in [(1.5,2.5),(3,4)]:
        ax.plot([lo,hi],[-.48,-.48],lw=3,color="#c59336",clip_on=False)
    ax.axvline(4,lw=1,color=INK,ls=":")
    cues.set(xlim=(-.55,1.55),xticks=[0,1],xticklabels=["Left high","Right high"])
    fig.text(.055,.105,"Upper row per seed = untreated. Lower = adapted. Gold marks odour exposure. Restart time is measured from 4 s.",color=INK,fontsize=9)
    fig.text(.055,.06,"Steering is the summed command in the adapted brain. Left should be positive and right negative. Red marks misses.",color=INK,fontsize=9)
    fig.savefig("docs/phase2-replication.png",dpi=140)


if __name__=="__main__":
    render()
