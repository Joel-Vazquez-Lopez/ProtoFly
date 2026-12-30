"""A51 command recount and causal synaptic verification."""
from depression_checks import check_commands
from bilateral_report import audit, BASE


def test_bilateral():
    check_commands(audit(),BASE)
