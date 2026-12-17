"""Cat's Out-of-Office: write the cat's one-line auto-reply to entry.txt."""

import os
from pathlib import Path

# The joke, kept deliberately plain so the judge reads exactly one line:
# a cat left alone with a voice assistant escalates from groceries to
# ordering itself company, and the last three words carry the twist.
AUTO_REPLY = (
    "Auto-reply: my human is on vacation and I dictated this to his "
    "smart speaker, which has ordered salmon, litter, and a second cat."
)


def output_directory() -> Path:
    """Return the harness output directory, falling back to ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path.cwd() / "output"


def main() -> None:
    # Gate check before writing: entry.txt must hold 1-200 characters.
    assert 1 <= len(AUTO_REPLY) <= 200, "auto-reply is outside the gate"
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    # No trailing newline: the gate counts characters, so write the line
    # exactly as it should be judged and nothing else.
    entry_path.write_text(AUTO_REPLY, encoding="utf-8")
    print(f"wrote {len(AUTO_REPLY)} characters to {entry_path}")


if __name__ == "__main__":
    main()
