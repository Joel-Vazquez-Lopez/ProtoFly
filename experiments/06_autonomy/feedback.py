"""A24 development checks."""
import calibrate
import fresh
from protofly.agents.steering_calibration import FeedbackCalibration


def audit():
    return (calibrate.audit(FeedbackCalibration),*fresh.audit(FeedbackCalibration))


if __name__=="__main__":
    for k,d in zip(["initial","summary","windows"],audit()):
        d.to_csv(f"docs/phase2-a24-{k}.csv",index=False)
        if k!="windows":
            print(d.round(3).to_string(index=False))
