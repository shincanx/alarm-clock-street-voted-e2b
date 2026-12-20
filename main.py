import os

TEXT = "Five stars: it wakes the neighbors first, so by the time it reaches me, the whole street has already voted that I get up."


def main():
    # The review is a single line; write it exactly, with no trailing newline,
    # so the gate counts precisely the characters of the joke itself.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
