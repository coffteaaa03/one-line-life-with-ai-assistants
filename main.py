"""Write the one-line entry, failing fast if it breaks the 140-char gate."""

import os

ENTRY = "It summarised 214 family messages as 'all good,' so I missed Sunday lunch and Mum now sends me screenshots."


def main():
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1 to 140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
