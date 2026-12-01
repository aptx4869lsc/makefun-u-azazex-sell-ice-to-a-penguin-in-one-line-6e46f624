#!/usr/bin/env python3
import os

LINE = "Penguin, you hold a fish in your beak and ice in your heart — trade the fish for a cube and finally taste summer."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
# rev 8
