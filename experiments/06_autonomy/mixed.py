"""A47. Matched central adaptation with lower projection gain."""
import sys
from populations import run,audit

if __name__=="__main__":
    if sys.argv[1]=="score":
        for name,d in zip(["summary","gates"],audit(["mixed"])):
            d.to_csv(f"docs/phase2-a47-{name}.csv",index=False)
            print(d.round(3).to_string(index=False))
    else:
        run(int(sys.argv[1]),["mixed"])
