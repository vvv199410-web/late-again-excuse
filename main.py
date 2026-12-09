import os

ENTRY = (
    "Sorry I'm late - my alarm clock and I had a disagreement about whether today was a workday, and it argued its case by staying silent."
)


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
