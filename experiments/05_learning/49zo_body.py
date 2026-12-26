"""49zo. Reuse unchanged physics and reports for integrated scores."""
from importlib import import_module
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", action="store_true")
    parser.add_argument("task", choices=["single", "choice"])
    args = parser.parse_args()
    modules = {"single": ("49zl_loop", "49zl_report"), "choice": ("49zm_choice", "49zm_report")}
    module = import_module(modules[args.task][args.report])
    if args.report:
        module.report("triple")
    else:
        module.main("triple")
