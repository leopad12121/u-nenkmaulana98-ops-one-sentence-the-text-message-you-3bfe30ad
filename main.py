#!/usr/bin/env python3
"""Write the unsent text message to /output/entry.txt.

One sentence, in the sender's own voice: 1,847 deletions, then the
forgiveness and the porch light. The eight candidates, their scores,
and the revision are recorded in CANDIDATES.md.
"""

import os

MESSAGE = (
    "I deleted this 1,847 times, so here it is plain: "
    "I forgive you, Dad — come home, the porch light's still on."
)


def main() -> None:
    # Revised after the local run: pin the exact measured length (108)
    # so any later wording drift fails loudly instead of silently.
    assert len(MESSAGE) == 108, "text wording drifted from the picked line"
    assert "\n" not in MESSAGE, "text must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
