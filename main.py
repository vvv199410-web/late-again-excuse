"""Late Again: the one-line excuse, written to /output/entry.txt.

The excuse: my alarm clock and I disagreed about whether today was
a workday — and it argued its case by staying silent.
"""

import os

ENTRY = (
    "Sorry I'm late - my alarm clock and I had a disagreement about whether today was a workday, and it argued its case by staying silent."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 140 characters, not only whitespace."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "alarm clock" in text, "the excuse blames the silent alarm clock"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
