"""Write a deterministic thank-you text for the make.fun AI judge."""

import os
from pathlib import Path
import unicodedata


TEXT = (
    "You stay long enough to hear where a sentence catches.\n"
    "Thank you for that small care.\n"
    "\n"
    "A loose button in a saucer, "
    "a needle already threaded, a chair drawn close to the light. "
    "Someone has noticed what needs mending.\n"
    "\n"
    "The coat will close all the way home."
)


def validate(text: str) -> None:
    """Reject text outside the bounty's length and character rules."""
    if not text:
        raise ValueError("Text must not be empty.")
    if len(text) > 1000:
        raise ValueError("Text must contain at most 1000 Unicode code points.")
    if text.isspace():
        raise ValueError("Text must not contain only whitespace.")
    if any(
        unicodedata.category(char) in {"Cc", "Cf", "Cs"} and char != "\n"
        for char in text
    ):
        raise ValueError("Text must not contain controls, formats, or surrogates except newline.")


def main() -> None:
    """Validate, write UTF-8 bytes, and verify the saved entry."""
    validate(TEXT)
    payload = TEXT.encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(payload)
    if output_path.read_bytes() != payload:
        raise OSError("Written entry does not match the intended UTF-8 bytes.")


if __name__ == "__main__":
    main()
