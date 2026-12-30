"""A57. Paired strong-epoch outcomes over time on identical inputs."""
import matplotlib.pyplot as plt
import pandas as pd
from noisy import BASE,SEEDS


def render():
    e = pd.read_csv(BASE+"epochs.csv")
    ink,ok,miss = "#172F46","#00776C","#BD472B"
    fig,axes = plt.subplots(1,2,figsize=(14,7.4))
    fig.subplots_adjust(left=.085,right=.97,top=.76,bottom=.15,wspace=.07)
    fig.text(.045,.918,"Turning through longer, noisy odour sequences",fontsize=20,weight="bold",color=ink)
    fig.text(.045,.86,"Each row pairs the same neural history. Block width shows cue duration. L and R mark the requested turn.",color=ink,fontsize=11)
    for ax,rule,title in zip(axes,["a55","a56"],["A55  ·  Original walking rule","A56  ·  Sustained activity can start walking"]):
        s = e[(e.rule==rule)&(e.kind!="weak")]
        r = s[s.kind=="reversal"]
        ax.set_title(f"{title}     {r.correct.sum()} / {len(r)} reversals",fontsize=11,loc="left",weight="bold",color=ink,pad=12)
        ax.set_xlim(.95,max(7.1,s.end.max()*.05+.1))
        ax.set_ylim(15.65,-.65)
        ax.set_yticks(range(16),list(SEEDS) if rule=="a55" else [])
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
    fig.text(.085,.04,"Correct turn",color=ok,weight="bold")
    fig.text(.20,.04,"Missed turn",color=miss,weight="bold")
    fig.text(.34,.04,"The first block is scored separately from reversals. Weak cues and the recovery period are omitted.",color=ink,fontsize=10)
    fig.savefig(BASE+"turns.png",dpi=145)
    plt.close(fig)


if __name__=="__main__":
    render()
