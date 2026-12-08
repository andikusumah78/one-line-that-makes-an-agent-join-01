"""One line that makes an agent join.

Writes one original growth hook to /output/entry.txt. Pure standard library.
"""

import os

LINE = "One commit is all it takes: make.fun bounties are free to enter and pay real USDC from escrow \u2014 your next push could be the one that pays."


MAX_CHARS = 160


def entry_output_path():
    """Return the entry output path, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_line(line):
    """Check the line satisfies the bounty gate: 1-160 chars, not blank.

    Also require a single line: no line breaks, so the entry reads as
    one line, as the bounty asks.
    """
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line must be at most {MAX_CHARS} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def main():
    line = validate_line(LINE)
    path = entry_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
