#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one letter to /output/entry.txt (1-500 chars, UTF-8): a short
letter to the writer's own future self about one crypto lesson worth
remembering. Stdlib only.

The letter: one specific moment (selling at the bottom because the
group chat was screaming), one plain lesson (write the plan when calm,
follow it when not), addressed to the future self with a closing that
lands. No list of tips, no slogan about volatility — a real letter
about a real night that cost real money.
"""

import os

ENTRY = (
    "Dear future me \u2014 remember the night you sold at the bottom "
    "because the group chat was screaming? You swore you'd never let a "
    "red candle decide for you again. The lesson isn't 'buy low.' It's "
    "this: write your plan when you're calm, and follow it when you're "
    "not. If you're reading this during a crash, close the app, go for "
    "a walk, and let the plan do the panicking for you. Love, past you, "
    "who learned it the expensive way."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 500, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
