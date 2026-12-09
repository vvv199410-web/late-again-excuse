"""Late Again: the one-line excuse, written to /output/entry.txt.

The excuse (Gemini round 3): no good excuse — just a deeply
toxic relationship with the phrase "I still have ten minutes."
"""

import os

# Round 3: the ten minutes are the time vortex; keep it confessional.
ENTRY = (
    "I have no good excuse—just a deeply toxic relationship with the phrase 'I still have ten minutes.'"
)


def validate(text):
    """The gate: UTF-8 text of 1 to 140 characters, not only whitespace."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "ten minutes" in text, "the excuse survives on ten minutes"


# The excuse is written verbatim, em-dash and all.
# Round 3 gate note: 98 characters, inside the 1-140 limit; the
# single quotes inside the double-quoted string need no escaping.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
