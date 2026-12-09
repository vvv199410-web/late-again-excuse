"""Late Again: the one-line excuse, written to /output/entry.txt.

The excuse (Gemini revision): I texted "stuck in traffic" from
home, hit all green lights, and had to circle the block twice to
protect the lie. The delay was method acting.
"""

import os

# Second pass: circling the block is the committed-liar detail; keep it.
ENTRY = (
    'Sorry I\'m late—I texted "stuck in traffic" from home, hit all green lights, and had to circle the block twice to protect the lie.'
)


def validate(text):
    """The gate: UTF-8 text of 1 to 140 characters, not only whitespace."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "green lights" in text, "the excuse survives on green lights and circling"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
