"""Late Again: the one-line excuse, written to /output/entry.txt.

The excuse (Gemini round 2): ready 20 minutes early, felt
invincible, sat on the bed holding one sock — and rejoined
reality 15 minutes late.
"""

import os

# Round 2: the single sock is the time vortex; keep it singular.
ENTRY = (
    "I got ready 20 minutes early, felt invincible, sat on my bed holding one sock, and rejoined reality 15 minutes late."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 140 characters, not only whitespace."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "one sock" in text, "the excuse survives on a single sock"


# The excuse is written verbatim, em-dash and all.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
