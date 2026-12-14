import os

ENTRY = "Ms. Hart, I finished it Wednesday, hated it, rebuilt all 12 pages Thursday, loathed that more, and at 5:52 today I emailed both versions to myself to decide, which is why you have neither."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
