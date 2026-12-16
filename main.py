"""The 3 A.M. Outage Status Page: One Calm Line.

Writes the single status line to /output/entry.txt. The line names the
hour and the outage plainly, cancels the panic instead of feeding it,
and is honest that the fix is being typed, not already in. The pajamas
and the one sock are the part only a 3 A.M. page could say.
"""

import os

LINE = (
    "3 A.M. status: production is down, the panic is cancelled, "
    "and the fix is being typed by the on-call in pajamas and one sock."
)


def main() -> None:
    # The gate takes 1-140 characters of UTF-8 on one line. The line is a
    # constant, so this guard can only fire if someone edits it past the
    # limit later -- better a loud local failure than a silent invalid.
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the judged text is exactly the line, and fewer
    # bytes win the exact-tie break.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
