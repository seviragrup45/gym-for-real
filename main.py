"""Generate the make.fun alarm-clock excuse competition submission.

Writes a validated, single-line UTF-8 entry to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``.
"""

import os
from pathlib import Path

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
MAX_CHARS = 160

ENTRY = (
    "I deleted your 6:14 'early start' at 2:37 a.m. when you typed 6.14 - 2.37 "
    "into the calculator, saw 3.77, and whispered 'basically four'; you needed "
    "more."
)


def validate(text: str) -> str:
    """Ensure the entry is a single non-empty line within the character limit."""
    value = text.strip()
    if not value:
        raise ValueError("Entry cannot be empty or whitespace only.")
    if "\n" in value or "\r" in value:
        raise ValueError("Entry must contain exactly one line.")
    if len(value) > MAX_CHARS:
        raise ValueError(
            f"Entry must be at most {MAX_CHARS} characters, got {len(value)}."
        )
    return value


def resolve_output_path() -> Path:
    """Return the target entry.txt path from MAKEFUN_OUTPUT_DIR or /output."""
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir / ENTRY_FILENAME


def main() -> None:
    """Validate and write the final competition entry."""
    entry = validate(ENTRY)
    output_path = resolve_output_path()
    output_path.write_text(f"{entry}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
