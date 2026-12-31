from transfer_checks import archive,tables
from handover_report import audit
from feedback_report import adjustments, MODES, command


def test_feedback():
    data = archive(80,MODES)
    tables(80,dict(changes=adjustments(data),**audit(data,MODES,command)))
