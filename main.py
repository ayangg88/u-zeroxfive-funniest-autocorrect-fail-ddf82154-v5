"""A parishioner's thank-you note, sent the Sunday evening after service.

The note is addressed to Pastor Mike and reads, from start to finish, like
an ordinary message of gratitude from someone in the congregation: warm,
polite, and sincere. One word inside it, though, is not the word the
sender meant to write. The phone's autocorrect swapped it quietly, so the
pastor's sermon is praised in terms nobody would ever choose on purpose —
and because the rest of the note stays perfectly proper, nothing in the
message ever hints that a slip happened. The joke lands precisely because
the writer clearly has no idea anything went wrong.

Running this module writes that single line, exactly as sent, to
``/output/entry.txt``.
"""

from pathlib import Path

MESSAGE = (
    "Pastor Mike, your semen on Sunday was truly moving, "
    "thank you for sharing it with us."
)


def main() -> None:
    """Validate the message and write it to /output/entry.txt."""
    if not 1 <= len(MESSAGE) <= 199:
        raise ValueError("entry must be between 1 and 199 characters")
    # The line is written byte-for-byte as sent: no trailing newline,
    # so the file content is exactly the message and nothing else.
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
