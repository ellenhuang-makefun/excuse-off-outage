import os

ENTRY_PARTS = [
    "Every retry generated ",
    "a new idempotency key, ",
    "so one customer bought ",
    "the same chair 47 times, ",
    "very decisively.\n",
]

def main():
    entry = "".join(ENTRY_PARTS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry, end="")

if __name__ == "__main__":
    main()
