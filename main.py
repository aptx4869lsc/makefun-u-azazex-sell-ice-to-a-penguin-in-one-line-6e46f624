#!/usr/bin/env python3
import os

LINE = "Penguin, you already own the cold — buy the ice and finally own the heat."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
