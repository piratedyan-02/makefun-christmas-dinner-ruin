#!/usr/bin/env python3
"""Entry for make.fun bounty u-garap-jel-one-line-that-ruins-christmas-dinner-dcfef28a by @piratedyan-02. Writes fixed text to entry.txt."""
import os
TEXT = "Quick toast before the turkey: I'm pregnant, it's not Mark's, and Grandma — yes, I did read the will you hid in the gravy boat."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
if __name__ == "__main__":
    main()
