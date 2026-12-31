"""A58. Fall timing and error counts from measured samples."""
import matplotlib.pyplot as plt
import pandas as pd
from stability import BASE


def render():
    ink,teal,red,gray = "#172F46","#00776C","#BD472B","#62768A"
    fig,(a,b) = plt.subplots(1,2,figsize=(12,5.6),gridspec_kw={"width_ratios":[1.45,1]})
    fig.subplots_adjust(left=.085,right=.97,top=.75,bottom=.22,wspace=.27)
    fig.text(.055,.91,"A58   |   Loss of balance and late steering errors",color=ink,weight="bold",fontsize=19)
    fig.text(.055,.84,"Left shows one matched history. Right compares the first and last three reversals in each of 16 histories.",color=ink,fontsize=11)
    for ax in (a,b):
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0,colors=ink,labelsize=9,pad=6)
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#e2e8ed")
    a.set_title("Thorax orientation in history 657014",loc="left",color=ink,weight="bold",pad=16)
    a.axhline(0,color=gray,lw=1)
    a.axvspan(1.55,1.65,color="#e1edf9",label="A56 walking burst")
    for rule,c in [("a55",teal),("a56",red)]:
        d = pd.read_csv(BASE+rule+"-detail.csv")
        a.plot(d.time,d.up,c=c,lw=2,label=rule.upper())
    a.set(xlim=(1.45,1.85),ylim=(-1.1,1.1),ylabel="Upright component",xlabel="Time (s)")
    a.set_xticks([1.45,1.5,1.55,1.6,1.65,1.7,1.75,1.8,1.85])
    a.annotate("Inverted at 1.719 s",xy=(1.719,0),xytext=(1.48,-.5),color=ink,arrowprops=dict(arrowstyle="->",color=ink))
    a.legend(frameon=False,ncol=3,loc="upper left",bbox_to_anchor=(0,-.18),fontsize=9)
    b.set_title("A56 missed reversals out of 48",loc="left",color=ink,weight="bold",pad=16)
    d = pd.read_csv(BASE+"comparison.csv")
    d = d[(d.panel=="all")&(d.rule=="a56")].set_index("period")
    for i,(name,col) in enumerate([("Full replay","misses"),("Fresh body","fresh_misses")]):
        bars = b.bar([i-.17,i+.17],d.loc[["early","late"],col],color=[teal,red],width=.31)
        b.bar_label(bars,fmt="%.0f",padding=4,color=ink)
    b.set_xticks([0,1],["Full replay","Fresh body"])
    b.set_ylim(0,19)
    b.set_yticks([0,4,8,12,16])
    b.legend(bars,["Early","Late"],frameon=False,ncol=2,loc="upper left",bbox_to_anchor=(0,-.18),fontsize=9)
    fig.savefig(BASE+"diagnosis.png",dpi=150)
    plt.close(fig)


if __name__=="__main__":
    render()
