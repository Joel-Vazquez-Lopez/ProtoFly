"""Fresh A25 validation of frozen feedback."""
from fresh import HELD,audit
from protofly.agents.steering_calibration import FeedbackCalibration

BASE = "docs/phase2-a25-"


def validate():
    return audit(FeedbackCalibration,HELD,BASE)


if __name__=="__main__":
    d,w = validate()
    print(d.round(3).to_string(index=False))
    d.to_csv(BASE+"summary.csv",index=False)
    w.to_csv(BASE+"windows.csv",index=False)
