"""Write a self-incriminating bug report subject line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "Bug: screen time says 5 hours a day \u2014 impossible, I only use my phone on the toilet"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
