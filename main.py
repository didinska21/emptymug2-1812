import os

ENTRY = (
    "Hey. It's 3 PM, I'm holding 2mm of cold regret, and you're reading "
    "the same email for the 4th time. Refill me, save us both."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
