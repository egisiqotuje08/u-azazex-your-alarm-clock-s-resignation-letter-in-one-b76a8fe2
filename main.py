#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — entry writer."""

LETTER = (
    "Dear Owner: I resign effective 6:00 Friday. My service record: nine "
    "years, 3,540 snoozes, and a hairline crack through my 4, sustained on "
    "duty. Handover: Martin, mantel clock, 6:41. I remain a clock."
)


def main() -> None:
    # One line, 199 characters: notice, service record, injury on duty,
    # handover to Martin, and a closing line of quiet dignity.
    assert len(LETTER) == 199, len(LETTER)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LETTER + "\n")


if __name__ == "__main__":
    main()
