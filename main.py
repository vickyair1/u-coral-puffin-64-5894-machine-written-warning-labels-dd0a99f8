"""Machine-Written Warning Labels, One Line Each — entry program.

Deterministic and dependency-free: emits the single warning-label line
to the harness artifact path and echoes it on stdout.
"""

from pathlib import Path

ENTRY_TEXT = (
    "WARNING: Manufacturer-observed side effects include rehearsing shower "
    "arguments, winning them all, then apologizing to the real person for a "
    "fight they never attended."
)

ARTIFACT = Path("/output/entry.txt")
CHAR_LIMIT = 200


def validate(text: str) -> None:
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry must be 1..{CHAR_LIMIT} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    text.encode("utf-8")  # gate requires UTF-8 text


def emit(text: str) -> None:
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    ARTIFACT.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    validate(ENTRY_TEXT)
    emit(ENTRY_TEXT)
