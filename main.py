import os
from pathlib import Path

ENTRY = "Mom's mapo tofu: fry the doubanjiang in oil until brick-red and cough-inducing, then add exactly 12 Sichuan peppercorns; Dad still pretends he isn't sweating."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
