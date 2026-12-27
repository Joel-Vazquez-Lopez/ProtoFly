"""Measured 49zzw contact history and native path responses."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch
from matplotlib.lines import Line2D
import pandas as pd

INK, GRAY = "#14334a", "#536979"
GREEN, ORANGE = "#00796d", "#ac491f"


def tile(ax,x,y,w,h,fill,border="none",lw=1):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=0.005,rounding_size=0.07",
                                facecolor=fill,edgecolor=border,linewidth=lw))


def routes():
    stages = pd.read_csv("docs/49zzx-stages.csv")
    stages = stages[stages.route.str.startswith("motor-")]
    fig,axes = plt.subplots(1,2,figsize=(15,9))
    fig.subplots_adjust(left=.025,right=.975,bottom=.115,top=.785,wspace=.04)
    fig.text(.04,.925,"Where did the reward signal weaken?",fontsize=23,color=INK,weight="bold")
    fig.text(.04,.873,"Each cell shows how often its activity changed in the predicted direction across 16 matched late comparisons.",
             fontsize=13,color=GRAY)
    for odor,ax in enumerate(axes):
        ax.set_xlim(-.58,4.58)
        ax.set_ylim(-.6,11.65)
        ax.axis("off")
        ax.set_title(["DM1","DM4"][odor],fontsize=17,weight="bold",color=[GREEN,ORANGE][odor],pad=9)
        for i,(_,g) in enumerate(stages[stages.odor==odor].groupby("route",sort=False)):
            y = 11-i
            for r in g.itertuples():
                x = r.step
                if x:
                    ax.plot([x-1,x],[y,y],color="#bdccd2",lw=1.6,zorder=-2)
                label = r.cell+" "+str(r.side)[0].upper()
                if r.step==0:
                    label += " ·"+str(r.root)[-3:]
                tile(ax,x,y,.91,.83,GREEN if r.reliable else "#eaf0f3",ORANGE if r.first_failure else "none",1.6)
                fg = "white" if r.reliable else INK
                ax.text(x,y+.14,label,ha="center",va="center",fontsize=8.1,color=fg)
                ax.text(x,y-.18,f"{r.positive}/16",ha="center",va="center",weight="bold",fontsize=9.6,color=fg)
    handles = [Patch(color=GREEN,label="Passed all response criteria"),Patch(facecolor="#eaf0f3",edgecolor=ORANGE,
               label="First step below threshold"),Patch(color="#eaf0f3",label="Below threshold")]
    fig.legend(handles=handles,ncol=3,loc="lower center",bbox_to_anchor=(.5,.04),frameon=False,labelcolor=INK)
    fig.text(.5,.026,"Rows follow anatomical paths from MBONs to steering or walking cells. Shared cells repeat across paths. Source numbers are the final three ID digits.",
             ha="center",fontsize=10,color=GRAY)
    fig.savefig("docs/49zzx-motor.png",dpi=150)
    plt.close(fig)


def contacts():
    df = pd.read_csv("docs/49zzw-results.csv")
    pairs = pd.read_csv("docs/49zzw-pairs.csv")
    fig,ax = plt.subplots(figsize=(12,8.5))
    fig.subplots_adjust(left=.04,right=.96,bottom=.105,top=.83)
    ax.axis("off")
    ax.set_xlim(-2.2,13.2)
    ax.set_ylim(-1.05,16.9)
    fig.text(.05,.927,"Which patch did the fly reach?",weight="bold",fontsize=22,color=INK)
    fig.text(.05,.875,"Each history splits at the dashed line. Sugar stays on the original odour in the upper branch and moves in the lower one.",
             fontsize=11,color=GRAY)
    for x,label in [(-1.35,"Start"), *[(i,str(i)) for i in range(1,12)],(12.45,"Late pairs")]:
        ax.text(x,16.35,label,color=GRAY,ha="center",weight="bold")
    for h in range(8):
        g = df[df.history==h]
        y = 15-2.06*h
        s = int(g.switch.iloc[0])
        target = int(g.initial.iloc[0])
        ax.text(-1.35,y,f"{h+1}   DM{1+target*3}",color=[GREEN,ORANGE][target],ha="center",va="center",weight="bold")
        tile(ax,5,y,.87,1.63,"#e3eaf1")
        tile(ax,s+2.5,y,1.92,1.72,"#dff1e8")
        ax.plot([1,s-1],[y,y],color="#c5cfd4",zorder=-1)
        ax.plot([s-.5]*2,[y-.85,y+.85],ls="--",color=GRAY,lw=1)
        for dy in [-.42,.42]:
            ax.plot([s-1,s,s+3],[y,y+dy,y+dy],color="#c5cfd4",zorder=-1)
        for row in g.itertuples():
            mid = y+{"prefix":0,"move":-.42,"stay":.42}[row.arm]
            ax.scatter(row.episode,mid,s=215,color=[GREEN,ORANGE,GRAY][row.contact],zorder=3)
            ax.text(row.episode,mid,["1","4","×"][row.contact],ha="center",va="center",weight="bold",
                    color="white",fontsize=9,zorder=4)
        wins = pairs[(pairs.history==h)&(pairs.offset>=2)].paired.sum()
        ax.text(12.45,y,f"{wins}/2",ha="center",va="center",weight="bold",color=INK)
    fig.legend(handles=[Line2D([],[],marker="o",color=color,ls="",label=label)
                        for color,label in [(GREEN,"DM1 reached"),(ORANGE,"DM4 reached")]]+
                       [Patch(color="#e3eaf1",label="Sugar withheld"),Patch(color="#dff1e8",label="Late comparison")],
               ncol=4,frameon=False,loc="lower center",bbox_to_anchor=(.5,.04),labelcolor=INK)
    fig.savefig("docs/49zzw-contacts.png",dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    contacts()
    routes()
