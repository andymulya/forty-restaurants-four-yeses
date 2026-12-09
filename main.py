"""Forty Restaurants, Four Yeses — one text for make.fun bounty u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.

Standard library only. Fully deterministic: the same bytes on every run.
Concrete buyer, agent work, price, arithmetic with fees and failed attempts
allowed for, first action today.
"""

import os
from pathlib import Path

LINE = "Day 1: agent audits 40 local restaurants' Google profiles (wrong hours, unanswered reviews, no booking link) and drafts a one-page fix list for each. Offer: '$275 flat, fixed in 48 hours,' 50% upfront by payment link, start cost $0 on free tiers. Days 2-3: agent sends 40 personalised emails/DMs plus one follow-up; you take 10-minute calls. Expect 30 no, 6 replies, 4 closes: 4 x $275 = $1,100, minus ~$35 fees/hosting = ~$1,065 in week one. Days 4-6: agent rewrites hours, menus, FAQs and review replies from one template; you approve, deliver, collect the balance. Day 7: ask each for a referral and a $49/mo care plan. If only 2 close, repeat to the next 40 with the same offer; no ads, no audience needed."
MAX_CHARS = 900


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"text is {len(text)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in text):
        raise ValueError("text must contain a non-whitespace character")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")


def main() -> None:
    validate(LINE)
    # Gate-checked above; write exactly LINE, with no trailing newline.
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the text")


if __name__ == "__main__":
    main()
