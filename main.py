import os
from pathlib import Path


def dad_reply():
    beats = [
        "Locked out again?",
        "Magnetic box under the rear bumper.",
        "Spare's in a mint tin marked NOT A KEY, there since 2019.",
        "Don't tell your mother.",
        "-Dad",
    ]
    return " ".join(beats)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(dad_reply(), encoding="utf-8")


if __name__ == "__main__":
    main()
