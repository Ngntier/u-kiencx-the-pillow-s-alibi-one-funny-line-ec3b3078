"""A pillow enters its plea, in exactly one line."""

import os


def deliver_alibi():
    # The defence rests after a single sentence; no exhibits, no encore.
    plea = (
        "As his pillow, I plead temporary softness: he whispered secrets "
        "into me for years, so this morning I whispered 'five more "
        "minutes' back \u2014 and he listened."
    )
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(plea)


if __name__ == "__main__":
    deliver_alibi()
