"""Funniest Sign on a Haunted Server Room Door — make.fun entry.

Writes one funny sign, at most 120 characters, to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no model calls.
"""

import os

SIGN = "WARNING: Do not unplug Rack 7. The ghost inside is 99.9% of our uptime."


def main() -> None:
    text = SIGN.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
