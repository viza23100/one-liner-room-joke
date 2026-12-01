"""Write a deterministic one-line programmer joke.
The written text must be 1 to 140 characters of UTF-8, not only whitespace.
"""

from pathlib import Path

# Keep the joke as a single constant so the output is deterministic.
JOKE = "I estimated the ticket at two hours. That was three sprints ago."


def validate() -> bool:
    try:
        text = Path("/output/entry.txt").read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    return 1 <= len(text) <= 140 and bool(text.strip())


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(JOKE.encode("utf-8"))
    if not validate():
        raise ValueError("Output must be valid UTF-8, 1 to 140 characters, and not only whitespace.")


if __name__ == "__main__":
    main()
