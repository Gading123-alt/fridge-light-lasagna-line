import os
from pathlib import Path

ENTRY = (
    "3:07 a.m.: you ate Mara's last slice of her dead mom's lasagna "
    "'so it wouldn't spoil,' then rehearsed blaming Dad—breakfast will "
    "hear the light was on."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
