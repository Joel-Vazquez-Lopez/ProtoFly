"""Render measured trajectories and replay controls using the public records."""
import numpy as np
import matplotlib.pyplot as plt
from withdrawal_report import read

ink,teal,orange,blue = "#172F46","#007C75","#CB552B","#4464B0"
plt.rcParams.update({"text.color":ink,"axes.labelcolor":ink,"axes.titleweight":"bold",
                     "xtick.color":ink,"ytick.color":ink,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.edgecolor":"#BACAD1","font.size":10})


def render():
    fig = plt.figure(figsize=(11,6.6))
    grid = fig.add_gridspec(2,3,left=.08,right=.96,top=.81,bottom=.13,hspace=.54,wspace=.31)
    fig.text(.055,.923,"Five seconds of drive, a minute of circling",fontsize=21,weight="bold")
    fig.text(.055,.865,"Empty arena   /   Recorded paths in mm   /   Orange shows the first 5 s. Dots mark the final position.")
    for i,(name,label) in enumerate(zip(["off","withdraw","repeat"],["Resting start","Drive removed  ·  620101","Drive removed  ·  620102"])):
        ax = fig.add_subplot(grid[0,i])
        d = read(name)
        x,y = d.x-d.x.iloc[0],d.y-d.y.iloc[0]
        ax.plot(x[100:],y[100:],color=teal,alpha=.72,lw=1)
        ax.plot(x[:101],y[:101],color=orange,lw=2)
        ax.scatter(x.iloc[-1],y.iloc[-1],color=ink,s=40,edgecolor="white",zorder=4)
        ax.set_title(label,fontsize=11)
        ax.set_aspect("equal")
        for v,lim in [(x,ax.set_xlim),(y,ax.set_ylim)]:
            center = (v.max()+v.min())/2
            lim(center-16,center+16)
        ax.grid(color="#e7eef0")
        ax.set_axisbelow(True)
    ax = fig.add_subplot(grid[1,:2])
    ax.axvspan(0,5,color=orange,alpha=.15)
    for name,color,label in zip(["withdraw","repeat","off"],[teal,blue,ink],["620101","620102","Resting start"]):
        d = read(name)
        ax.plot(np.arange(60)+.5,d.spikes.to_numpy()[1:].reshape(60,20).sum(1)/1000,
                color=color,label=label,lw=1.6,ls="--" if name=="repeat" else "-")
    ax.set(xlim=(0,60),ylim=(-5,110),xlabel="Time (s)",ylabel="Thousands of spikes / s")
    ax.set_title("Whole-brain activity after drive ends at 5 s",loc="left",fontsize=11)
    ax.legend(loc="center",ncol=3,frameon=False,fontsize=9)
    ax = fig.add_subplot(grid[1,2])
    with np.load("docs/phase2-a03.npz") as f:
        for mode,color,label in zip(["original","straight","mirror"],[teal,ink,orange],["Original","Zero","Mirrored"]):
            for name in ["withdraw","repeat"]:
                a = f[name+"_"+mode]
                ax.plot(a[:,0],np.unwrap(a[:,5])/(2*np.pi),color=color,lw=1.4)
            ax.text(63,np.unwrap(a[:,5])[-1]/(2*np.pi),label,color=color,va="center",fontsize=9)
    ax.set(xlim=(0,85),xticks=[0,20,40,60],xlabel="Time (s)",ylabel="Net turns (left positive)")
    ax.set_title("Same walk, different steering",fontsize=11)
    fig.savefig("docs/phase2-arena.png",dpi=150)


if __name__=="__main__":
    render()
