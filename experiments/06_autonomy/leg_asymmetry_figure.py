"""Show all 48 A110 measurements without selecting by effect size."""
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import pandas as pd
import numpy as np
from leg_asymmetry_report import BASE, TESTS, PAIRS


def draw():
    d = pd.read_csv(BASE+"screen.csv")
    d["scaled"] = d["median"]/d.threshold
    labels = ["Coxa yaw","Coxa pitch","Coxa roll","Femur pitch","Femur roll","Tibia pitch",
              "Tarsus pitch","Forward position","Outward position","Height","Reach","Contact fraction",
              "Forward force","Outward force","Vertical force","Rightward moment"]
    ink = "#19384c"
    cmap = LinearSegmentedColormap.from_list("paired",["#ad4729","#f5f7f7","#087471"])
    fig,axes = plt.subplots(1,2,figsize=(10,8))
    fig.subplots_adjust(left=.235,right=.96,top=.79,bottom=.13,wspace=.16)
    fig.text(.045,.93,"Which leg differences track the drift?",size=19,weight="bold",color=ink)
    fig.text(.045,.88,"Each cell compares previously steered and neutral histories. Teal indicates positive values and rust indicates negative values.",size=9.5,color=ink)
    for k,(key,title,limit) in enumerate([("scaled","Median shift ÷ size threshold",1.),("rho","Rank correlation with drift",.55)]):
        ax = axes[k]
        x = d.pivot(index="measure",columns="pair",values=key).loc[TESTS,PAIRS].values
        ax.imshow(x,cmap=cmap,vmin=-limit,vmax=limit,aspect="auto")
        ax.set_title(title,pad=12,color=ink,size=11,weight="bold")
        ax.set_xticks(range(3),["Front","Middle","Hind"])
        ax.xaxis.tick_top()
        ax.set_yticks(range(16),labels if k==0 else [""]*16)
        ax.tick_params(length=0,pad=7,colors=ink,labelsize=9)
        ax.spines[:].set_visible(False)
        for y in (6.5,10.5,11.5,14.5):
            ax.axhline(y,color="white",lw=2.5)
        for (i,j),v in np.ndenumerate(x):
            label = "—" if not np.isfinite(v) else f"{v:.2f}" if abs(v)>=.005 else "0.00"
            ax.text(j,i,label,ha="center",va="center",color="white" if abs(v)>.64*limit else ink,fontsize=9)
    fig.text(.045,.065,"A shift of ±1 meets the magnitude threshold. Correlations use signed differences before orientation by the median.",size=9,color=ink)
    fig.text(.045,.038,"A lead must also pass checks across cue sides, gait phases, time periods and histories, with adjustment for 48 tests.",size=9,color=ink)
    fig.savefig(BASE+"comparison.png",dpi=140)
    plt.close(fig)


if __name__=="__main__":
    draw()
