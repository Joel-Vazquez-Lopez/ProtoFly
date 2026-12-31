"""A60 ground contacts, upright component and commanded amplitude in 657014."""
import numpy as np
import matplotlib.pyplot as plt
from reflex import BASE,MODES


def render():
    fig,axes = plt.subplots(3,1,figsize=(11,7),sharex=True)
    fig.subplots_adjust(left=.12,right=.965,top=.75,bottom=.11,hspace=.22)
    ink = "#172F46"
    fig.text(.055,.923,"Ground contact and balance during a restart",fontsize=19,weight="bold",color=ink)
    fig.text(.055,.866,"History 657014   ·   Shading marks the 100 ms walking burst. Negative upright values indicate inversion.",color=ink,fontsize=10)
    for ax in axes:
        ax.axvspan(1.55,1.65,color="#e1edf9")
        ax.set_xlim(1.43,1.86)
        ax.spines[:].set_visible(False)
        ax.grid(axis="y",color="#e2e8ed")
        ax.tick_params(length=0,colors=ink,pad=6)
    for mode,c,label in zip(MODES,["#bd462c","#00776c","#465a94"],["A59 Blend","Physical feedback","Fixed reduction"]):
        with np.load(BASE+mode+".npz") as f:
            s = f["657014_"+mode+"_sensor"]
        x = np.arange(len(s))*.001
        axes[0].plot(x,1-2*(s[:,1]**2+s[:,2]**2),color=c,label=label,lw=2)
        axes[1].plot(x,np.convolve(s[:,7:13].sum(1),np.ones(5)/5,mode="same"),color=c,lw=1.3)
        axes[2].plot(x,s[:,6],color=c,lw=1.8)
    axes[0].axhline(0,color=ink,lw=.7)
    axes[0].set(ylim=(-1.1,1.1),ylabel="Upright component")
    axes[1].set(ylim=(-.2,6.2),yticks=[0,2,4,6],ylabel="Legs in contact\n(5 ms mean)")
    axes[2].set(ylim=(.53,1.03),ylabel="Joint excursion\n(scale)",xlabel="Time (s)")
    axes[0].legend(loc="lower center",bbox_to_anchor=(.5,1.03),frameon=False,ncol=3,fontsize=10)
    fig.savefig(BASE+"contact.png",dpi=145)
    plt.close(fig)


if __name__=="__main__":
    render()
