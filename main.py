"""Write a self-incriminating bug report subject line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "Bug: self-checkout keeps calling an attendant whenever I scan my steak as an onion"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
