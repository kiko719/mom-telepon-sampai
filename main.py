"""Entry for make.fun: Your Mom's Most Repeated Line.

"Telepon kalau sudah sampai": the doorway scene as the child leaves.
Mama does not hold the child back; she leaves one sentence behind.
The twist is what she waits for: not the news that the child arrived
safe, but proof the child still remembers -- the call itself is the
safety line, not the message. Standard library only.
"""

import os

CALL = "Telepon Mama begitu sampai"
# The twist: she waits for proof the child still remembers her number,
# not for the safety news itself -- the call is the safety line.
TWIST = (
    "bukan kabar selamatnya yang ditunggu, "
    "tapi buktinya kamu masih ingat nomor Mama."
)

LINE = CALL + " \u2014 " + TWIST


def output_path():
    """Where the harness expects the entry text."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def validate(text):
    """Gate mirror: 1-200 chars, single line, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded")
    if len(text) > 200 or "\n" in text or "\r" in text:
        raise ValueError("entry must be one line of at most 200 characters")
    return text


def main():
    text = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
