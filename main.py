"""Midnight Fridge Roast — make.fun entry.

One line roasting a smart fridge that locks itself after midnight.
The joke is built on specific details (midnight, a 2 AM taco, a
$3,000 price tag) in three beats: the lock, the escalation (the
snack is logged as a security incident and reported to my own
phone), and the punchline reveal (the appliance snitches on me).
Fully deterministic: a single fixed string, no randomness, no
clock, no network, no reads — every run writes the same line.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os
import sys

ENTRY = (
    "My fridge locks at midnight, logs my 2 AM taco as a security "
    "incident, and emails my phone a sleep-hygiene tip — a $3,000 "
    "appliance that snitches on me to my own phone."
)

# The sealed gate allows 1-200 characters; the judge brief says
# under 200 characters. 199 is the intersection, so enforce it.
MIN_CHARS = 1
MAX_CHARS = 199


def check(entry):
    """Return an error string, or None when the entry is valid."""
    if not entry or not entry.strip():
        return "entry is empty"
    if "\n" in entry or "\r" in entry:
        return "entry must be exactly one line"
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        return f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(entry)}"
    if entry != entry.strip():
        return "entry must not start or end with whitespace"
    return None


def main():
    error = check(ENTRY)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
