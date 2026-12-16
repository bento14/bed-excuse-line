#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave (make.fun entry, v2).

One line to /output/entry.txt, nothing else.

v1 fell from 1122/4035 to 3718/6008: its veto was clever but
abstract, and it named almost none of the concrete bed detail the
judge brief rewards. v2 is a scene instead of an argument. Monday
comes looking for the owner; the bed hides them under the blanket
and tells Monday they died in their sleep. Getting up would expose
the bed as a liar, so the owner has to stay. Monday dread and the
warm blanket are both details the brief names; the death lie is
the twist, and it lands on first read.

Second-pass revision (thinking_revised): the draft only reported a
phone call -- "Monday called asking for you; I told it you died in
your sleep" -- so the bed did nothing physical and no blanket
appeared. The revision has the bed actively hide the owner under
the blanket (criterion 1, and the brief's warm-blanket detail),
keeps Monday and the death lie, and ends on the owner's obligation
not to expose the bed: "don't get up and make me a liar." Read
aloud, "came looking for you" also sets the scene faster than
"called asking for you". Candidates and the head-to-head gate
against v1 are in CANDIDATES.md.
"""

import os
import sys

MAX_CHARS = 280

# Three beats: Monday arrives, the bed hides and lies, the debt.
MONDAY = "Monday came looking for you"
HIDE = "I hid you under the blanket and told it you died in your sleep"
DEBT = "don't get up and make me a liar"


def build_line():
    """Join the three beats into the single entry line."""
    return "%s; %s \u2014 %s." % (MONDAY, HIDE, DEBT)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
