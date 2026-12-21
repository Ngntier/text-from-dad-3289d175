"""Emit one dad reply text for the make.fun entry."""

import os
from pathlib import Path


# Tightened for punch: the spare-tire reveal lands before the final jab.
DAD_TEXT = (
    "Good, your car passed inspection. Now check the spare tire, "
    "it has been flat since graduation and optimism is not a jack."
)

assert 1 <= len(DAD_TEXT) <= 160


def deliver(message):
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(message + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver(DAD_TEXT)
