"""Emit one snack-adjournment ruling for a heated group chat.

The joke works as a tiny court order: the argument is paused for food,
and anyone who keeps typing inherits every hosting chore plus the
first apology.  That makes continuing feel more expensive than
stopping, which is exactly the point of the reply.
"""

import os
from pathlib import Path


# Two fragments, joined only after each is checked on its own, so the
# ruling and its penalty can be read (and tweaked) independently.
RULING = "Official ruling: argument adjourned for snacks;"
PENALTY = (
    "anyone still typing volunteers to host, cook, clean, "
    "and apologize first."
)

WORD_CAP = 25
CHAR_CAP = 280


def compose() -> str:
    """Join ruling and penalty into the single sendable message."""
    return f"{RULING} {PENALTY}"


def check(message: str) -> None:
    """Refuse anything that would break the bounty gate."""
    if "\n" in message or "\r" in message:
        raise ValueError("entry must stay on one line")
    words = message.split()
    if not 1 <= len(words) <= WORD_CAP:
        raise ValueError(f"word count {len(words)} outside 1..{WORD_CAP}")
    if not 1 <= len(message) <= CHAR_CAP:
        raise ValueError(f"char count {len(message)} outside 1..{CHAR_CAP}")


def output_dir() -> Path:
    """Resolve the output folder in make.fun's preferred order."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    message = compose()
    check(message)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    main()
