import os
from pathlib import Path

ENTRY = "Dad's potstickers: splash in 2 spoonfuls of water, lid for 90 seconds until the hiss fades — golden, glass-crisp bottoms, juicy tops, and he claims the darkest as tax."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
