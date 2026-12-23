"""Empty mug 3 PM text entry.

The mug texts like a coworker who has seen the draft: it is empty,
it is 3pm, and its refill is the only thing between the drinker
and sending THAT email to HR. One line, first person, punchline last.
"""

import os

LINE = (
    "hey, it's your mug. it's 3pm, i'm empty, and you're about to "
    "send THAT email. refill me \u2014 i'm the only thing between you and HR."
)


def main() -> None:
    if "\n" in LINE or not (1 <= len(LINE) <= 160):
        raise ValueError(f"entry must be one line of at most 160 chars, got {len(LINE)}")
    if LINE.startswith('"') or LINE.endswith('"'):
        raise ValueError("entry must not be wrapped in quotation marks")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} chars")


if __name__ == "__main__":
    main()
