#!/usr/bin/env python3
import os

ENTRY = "I missed it because I treated 'Deadline: Friday' as a meeting invite, made an agenda, booked Room 3, and only at 4:59 realized nobody was coming, just the consequences."


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        os.chmod("/output", 0o755)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
