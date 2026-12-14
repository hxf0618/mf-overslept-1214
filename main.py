import os

# Revision: swapped a generic dream-work setup for the answered
# inbox, which makes the unpaid-overtime punchline specific.
ENTRY = (
    "I dreamed I answered every email at work, so actually waking up "
    "felt like unpaid overtime."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
