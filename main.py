#!/usr/bin/env python3
"""Machine-written warning label entry.

Writes a single sealed-gate warning label to /output/entry.txt.
The label is assembled from named parts, validated before writing,
and published atomically so readers never see a partial file.
"""

import os
import sys
import tempfile
from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 200

PREFIX = "WARNING: "
SUBJECT = "Manufacturer-observed side effects include "
EFFECT_ONE = "rehearsing shower arguments"
EFFECT_TWO = "winning them all"
EFFECT_THREE = "then apologizing to the real person for a fight they never attended."


def build_label() -> str:
    """Assemble the warning label from its named parts."""
    effects = ", ".join((EFFECT_ONE, EFFECT_TWO, EFFECT_THREE))
    return f"{PREFIX}{SUBJECT}{effects}"


def validate_label(label: str) -> None:
    """Validate the sealed-gate constraints for the label."""
    if not isinstance(label, str):
        raise TypeError("label must be a string")

    if not (MIN_LENGTH <= len(label) <= MAX_LENGTH):
        raise ValueError(
            f"label length must be between {MIN_LENGTH} and {MAX_LENGTH} characters"
        )

    if "\n" in label or "\r" in label:
        raise ValueError("label must be a single line")

    # Raises UnicodeEncodeError if the text cannot be encoded as UTF-8.
    label.encode("utf-8")


def write_atomically(path: Path, content: str) -> None:
    """Write content to path atomically, creating the parent directory."""
    path.parent.mkdir(parents=True, exist_ok=True)

    data = content.encode("utf-8")
    fd, temp_name = tempfile.mkstemp(
        dir=str(path.parent),
        prefix=f"{path.name}.",
        suffix=".tmp",
    )
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates mode 0600; the grader reads outputs as another
        # user, so publish with mode 0644 (readable by any user).
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, path)
    except BaseException:
        try:
            temp_path.unlink()
        except FileNotFoundError:
            pass
        raise


def main() -> int:
    label = build_label()
    validate_label(label)
    write_atomically(OUTPUT_PATH, label)
    return 0


if __name__ == "__main__":
    sys.exit(main())
