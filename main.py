import os
import sys

ENTRY = "Freelance Ghostwriter for Houseplants"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"LEN={len(ENTRY)}")
    if not (1 <= len(ENTRY) <= 60) or not ENTRY.strip():
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
