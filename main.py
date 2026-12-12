"""Writes this entry's one-line recipe to entry.txt in the output directory."""

import os

LINE = "400g frozen peas, 60g salted butter, 1 lemon: boil 90 seconds, crush half with butter and zest, fold the rest whole — sweet, bright, spring tasting-menu."


def main():
    os.umask(0o022)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = out + "/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
