#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave (make.fun entry).

One line to /output/entry.txt, nothing else. The bed's excuse is not
warmth or gravity -- every entry will say that. It is evidence: the
owner kicked the blanket off at 3 a.m. and begged for it back two
minutes later, so the bed no longer trusts any decision made before
sunrise and vetoes this one too. Concrete timestamps, a betrayal and
a reversal, then the veto lands as the twist.

Second-pass revision (thinking_revised): the draft ended "...I don't
trust your decisions before sunrise" -- funny, but it only implied
staying. Adding "so this one's vetoed: stay" makes the bed actively
refuse to let the owner up, which is criterion 1, and "pre-sunrise"
tightens the rhythm on read-aloud. Rejected runners-up are recorded
in CANDIDATES.md with the gate rationale.
"""

import os
import sys

MAX_CHARS = 280

# Three beats: the kick, the begging, the veto.
KICK = "You kicked the blanket off at 3 a.m."
BEG = "begged for it back at 3:02"
VETO = "I don't trust your pre-sunrise decisions, so this one's vetoed: stay."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s, %s \u2014 %s" % (KICK, BEG, VETO)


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
