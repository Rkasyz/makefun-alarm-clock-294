"""Entry #294: The Alarm Clock's Funniest Excuse.

Writes the competition entry line to the output file. Standard library
only, deterministic, and safe to run repeatedly.
"""

import os


ENTRY = "I gave up ringing and started snoring along. It was lovely."


def output_path() -> str:
    """Return the path of the entry file inside the output directory."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def verify(text: str) -> bool:
    """Check the entry fits the one-liner rules.

    The entry must be 1-100 characters, a single line, with no
    leading or trailing whitespace.
    """
    if not (1 <= len(text) <= 100):
        return False
    if "\n" in text or "\r" in text:
        return False
    if text != text.strip():
        return False
    if any(not ch.isprintable() for ch in text):
        return False
    return True


def main() -> None:
    if not verify(ENTRY):
        raise ValueError("entry failed verification")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back what landed on disk and make sure it is exactly the entry.
    with open(path, "r") as handle:
        written = handle.read()
    if written != ENTRY or not verify(written):
        raise ValueError("written output does not match the entry")


if __name__ == "__main__":
    main()
