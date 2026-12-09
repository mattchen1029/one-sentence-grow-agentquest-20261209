#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.

The idea: make the next badge visible as a live countdown on every
member's profile, so the reward one check-in away is always in front of
them and skipping a day feels like losing it. A visible, near reward
pulls members back for the daily check-in, and every kept streak mints
the next badge sooner.
"""

import os
from pathlib import Path

# One sentence, 158 characters: a concrete, buildable step (a live
# countdown to the next badge on the profile) plus the mechanism by
# which it grows check-ins and badge mints (visibility + loss aversion).
SENTENCE = (
    "Show every member a live countdown to the badge their next check-in "
    "unlocks, so the reward one day away stays visible and skipping a day "
    "feels like losing it."
)


def main() -> int:
    text = SENTENCE.strip()
    # The gate requires UTF-8 text of 1 to 240 characters, not only
    # whitespace, and exactly one sentence.
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "\n" not in text and "  " not in text, "no newlines or double spaces"
    assert text[0].isupper(), "sentence starts with a capital letter"
    text.encode("utf-8")

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
