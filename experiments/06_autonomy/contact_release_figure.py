"""Show A112 contact delivery against A111 and the resulting yaw change."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from contact_release_report import BASE, ACTIVE


def draw():
    d = pd.read_csv(BASE+"delivery.csv")
    g = pd.read_csv(BASE+"gates.csv").set_index("arm").loc[ACTIVE]
    ink,teal,rust = "#19384c","#007f79","#b2522b"
    fig,axes = plt.subplots(1,3,figsize=(12,5.6),sharey=True,gridspec_kw={"width_ratios":[1,1,1.3]})
    fig.subplots_adjust(left=.14,right=.97,top=.72,bottom=.23,wspace=.2)
    fig.text(.04,.91,"What changes when the feet control release?",size=19,weight="bold",color=ink)
    fig.text(.04,.84,"Placement is measured at contact relative to unchanged walking. Positive drift reductions favour the adjustment.",size=10,color=ink)
    y = np.arange(len(g))
    for k,(leg,title) in enumerate([("LF","Left front"),("RF","Right front")]):
        ax = axes[k]
        ax.set_title(title,size=12,weight="bold",color=ink)
        for j,arm in enumerate(ACTIVE):
            sub = d[(d.leg==leg)&(d.arm==arm)].sort_values("history")
            for idx,(key,name,col) in enumerate([("fixed_contact","Fixed release",rust),("contact","Contact release",teal)]):
                vals = sub[key].to_numpy()*1000
                ax.scatter(vals,j+(idx-.5)*.24+np.array([-.035,.035]),s=35,color=col,
                           label=name if j==0 else None,zorder=3)
        ax.set_xlabel("Shift (µm)",labelpad=9,color=ink)
    limits = np.array([axes[k].get_xlim() for k in (0,1)])
    for ax in axes[:2]:
        ax.set_xlim(min(-1,limits[:,0].min()),limits[:,1].max())
    bx = axes[-1]
    bx.set_title("Drift gap reduction",size=12,weight="bold",color=ink)
    bx.hlines(y,np.degrees(g.low),np.degrees(g.high),color=teal,lw=2.2)
    bx.scatter(np.degrees(g.reduction),y,color=teal,s=48,zorder=3)
    bx.axvline(np.degrees(.05),ls="--",color=rust,lw=1.5)
    bx.set_xlabel("Degrees",labelpad=9,color=ink)
    axes[0].set_yticks(y,["Wider","Narrower","Both left","Both right"])
    for panel in axes:
        panel.axvline(0,color=ink,lw=.8)
        panel.set_ylim(3.55,-.55)
        panel.tick_params(length=0,pad=7,colors=ink)
        panel.grid(axis="x",color="#dce4e8",lw=.7)
        panel.set_axisbelow(True)
        panel.spines[:].set_visible(False)
    fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",bbox_to_anchor=(.47,.05),ncol=2,frameon=False)
    fig.text(.04,.025,"Placement dots show medians for neutral and previously steered histories. Lines show 98.75% intervals. The dashed line marks the 2.86° goal.",size=9,color=ink)
    fig.savefig(BASE+"comparison.png",dpi=135)
    plt.close(fig)


if __name__=="__main__":
    draw()
