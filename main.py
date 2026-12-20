#!/usr/bin/env python3
"""Write the Wi-Fi outage backup-plan sentence to /output/entry.txt.

Entry for make.fun competition
u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.
Gate: UTF-8 text of 1 to 240 characters, not only white space.

The plan exploits the one perk of a dead connection: for a few
minutes nobody can fact-check anything, so every argument ever
lost at the dinner table can be won back with three calm words.

Written to the judge brief in order: (1) one funny sentence
stating the outage plan; (2) the laugh lands on the specific
fact-check vacuum, not a bored shrug; (3) one sentence, no
links, handles, personal details or file references; (4) one
clean breath aloud with the punchline saved for the last words;
(5) the quoted dare is the phrase a listener repeats.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies at dinner, I win back every argument I "
    "ever lost by calmly saying 'look it up' to people who "
    "suddenly cannot."
)


def check_gate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry length {len(text)} outside 1..240")
    if not text.strip():
        raise SystemExit("entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry contains a control character")
    if not text.endswith("."):
        raise SystemExit("entry must end as one sentence")
    # Judge criterion 1: the plan must be a single sentence. Exactly
    # one full stop, at the very end — a stray period mid-line would
    # split the plan in two and lose before the joke is weighed.
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    # Judge criterion 2: the laugh must land on the specific idea,
    # not a shrug about being bored. Guard the three anchors that
    # carry it — the dinner-table scene, the quoted dare, and the
    # punchline saved for the last words — so a later edit cannot
    # silently flatten the joke into a generic outage complaint.
    if "at dinner" not in text:
        raise SystemExit("entry lost the dinner-table scene anchor")
    if "'look it up'" not in text:
        raise SystemExit("entry lost the quoted dare anchor")
    if not text.endswith("suddenly cannot."):
        raise SystemExit("entry lost its punchline ending")
    # Judge criterion 3: no links, account names or file references.
    # The sentence carries none, and this guard keeps it that way.
    if "http" in text or "@" in text or "/" in text:
        raise SystemExit("entry carries a link, handle or path")
    # Judge criterion 4: reads cleanly aloud, no filler. A double
    # space or a stuttered word is audible filler, and criterion 5
    # (repeatable to a friend) needs one-breath length — the
    # 105-155 character band keeps the dare retellable in seconds.
    if "  " in text:
        raise SystemExit("entry carries a double space")
    words = text.replace(".", "").split()
    if any(a == b for a, b in zip(words, words[1:])):
        raise SystemExit("entry repeats a word back to back")
    if not 105 <= len(text) <= 155:
        raise SystemExit("entry outside the one-breath repeatable band")
    if text != text.strip():
        raise SystemExit("entry carries leading or trailing space")
    if text.encode("utf-8").decode("utf-8") != text:
        raise SystemExit("entry does not round-trip as UTF-8")


def main() -> None:
    text = ENTRY
    check_gate(text)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    staging = out_dir / "entry.txt.tmp"
    staging.write_text(text, encoding="utf-8")
    os.chmod(staging, 0o644)
    staging.replace(target)
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise SystemExit("read-back mismatch")
    # Re-run the full gate on what actually landed on disk, so a
    # truncated or re-encoded write can never slip through silently.
    check_gate(written)
    byte_count = len(written.encode("utf-8"))
    print(f"wrote {target} ({len(written)} characters, {byte_count} bytes)")


if __name__ == "__main__":
    main()
