"""A55. Show every strong epoch in both mechanical replays."""
import pandas as pd
import matplotlib.pyplot as plt
from irregular import BASE,SEEDS


def render():
    e = pd.read_csv(BASE+"epochs.csv")
    ink,ok,miss = "#172F46","#00776C","#BD472B"
    fig,axes = plt.subplots(1,2,figsize=(11,6.8))
    fig.subplots_adjust(left=.10,right=.97,top=.76,bottom=.15,wspace=.10)
    fig.text(.045,.918,"Turning under unpredictable odour changes",fontsize=19,weight="bold",color=ink)
    fig.text(.045,.86,"Each row is one fresh history. Block width shows cue duration. L and R mark the requested turn.",color=ink,fontsize=11)
    for ax,rule,title in zip(axes,["original","sensory"],["Original steering","A54 sensory steering"]):
        s = e[(e.rule==rule)&(e.kind!="weak")]
        r = s[s.kind=="reversal"]
        ax.set_title(f"{title}     {r.correct.sum()} / {len(r)} reversals",fontsize=11,loc="left",weight="bold",color=ink,pad=12)
        ax.set_xlim(.9,3.8)
        ax.set_ylim(15.65,-.65)
        ax.set_yticks(range(16),list(SEEDS) if rule=="original" else [])
        ax.set_axisbelow(True)
        ax.grid(axis="x",color="#e2e8ed")
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0,colors=ink,labelsize=9,pad=6)
        ax.set_xlabel("Seconds from start",color=ink)
        for row in s.itertuples():
            y = row.seed-SEEDS.start
            x = row.start*.05
            w = (row.end-row.start)*.05
            ax.barh(y,w,left=x,height=.88,color=ok if row.correct else miss,edgecolor="white",linewidth=1)
            ax.text(x+w/2,y,"L" if row.side==1 else "R",color="white",fontsize=8,ha="center",va="center",weight="bold")
    fig.text(.1,.037,"Correct turn",color=ok,weight="bold")
    fig.text(.24,.037,"Missed turn",color=miss,weight="bold")
    fig.text(.4,.037,"The first block is scored separately from reversals. Weak cues are omitted.",color=ink,fontsize=9)
    fig.savefig(BASE+"turns.png",dpi=150)
    plt.close(fig)


if __name__=="__main__":
    render()
