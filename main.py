"""One-line entry: mushrooms, cream and thyme, dry-seared first.

The trick is sequence: mushrooms brown in a bare pan before any cream
arrives, so the sauce tastes like a steakhouse reduction, not soup.

The program writes exactly one line (at most 160 characters) to
entry.txt inside the output directory named by MAKEFUN_OUTPUT_DIR,
falling back to /output when the variable is not set.
"""

import os

LINE = (
    "Mushrooms, cream, thyme: dry-sear torn mushrooms 6 min in a bare "
    "pan until they squeak and bronze, then reduce cream and thyme to "
    "a glossy steakhouse sauce."
)


def output_path():
    """Return the entry.txt path inside the harness output directory."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    """Write the single recipe line as UTF-8 bytes with mode 0644."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 160, "line must fit the 160 character gate"
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
