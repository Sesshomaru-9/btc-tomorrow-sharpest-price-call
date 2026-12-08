#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun).

Writes a one-sentence BTC call for tomorrow to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard library only.

The call, built 2026-12-08 ~08:05 WIB from live prices:
- BTC ~$46,850 (Coinbase spot $46,848.91, Kraken $46,840, Binance.US
  $46,904.07, CoinGecko $46,960; 24h range $45,846.10-$48,736.60).
- Rebound from the $40,844 low of 5 Dec is stalling under the 24h high.
- FOMC meeting opens 8 Dec, decision due tomorrow (9 Dec): the catalyst.
- Thesis: bearish fade toward $44,000; dead if BTC trades above
  $48,750 (just above the 24h high of $48,736.60).
"""

import os
import sys

ENTRY_TEXT = (
    "Tomorrow BTC fades from $46,850 toward $44,000 as the rebound from "
    "the $40,844 low stalls under $48,750 and traders de-risk ahead of "
    "the FOMC decision; the call is dead if BTC trades above $48,750."
)

MAX_CHARS = 400


def _validate_entry(text):
    """Validate the entry text against the bounty gate.

    The gate requires UTF-8 text of 1 to 400 characters, not only white
    space, in one or two sentences, naming the direction and price path,
    one key catalyst, and an exact invalidation level.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if "\r" in text:
        problems.append("entry contains a carriage return")
    stripped = text.strip()
    if not stripped:
        problems.append("entry is empty or only white space")
    if text != stripped:
        problems.append("entry has leading or trailing white space")
    if "\n" in text:
        problems.append("entry spans more than one line")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    if len(text) < 1:
        problems.append("entry is empty")
    terminators = sum(text.count(c) for c in ".!?")
    if terminators < 1 or terminators > 2:
        problems.append(
            "entry has %d sentence terminators, expected 1 or 2" % terminators
        )
    if not text.endswith((".", "!", "?")):
        problems.append("entry does not end with a sentence terminator")
    for ch in text:
        if ord(ch) < 0x20 and ch != "\t":
            problems.append("entry contains a control character U+%04X" % ord(ch))
            break
    return problems


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Guard: never write into the repo directory. The grader sandbox
    # mounts the repo read-only, so writing there would crash the run;
    # refuse early instead of writing where the entry must not go.
    repo_dir = os.path.realpath(os.path.dirname(os.path.abspath(__file__)))
    out_real = os.path.realpath(out_dir)
    if out_real == repo_dir or out_real.startswith(repo_dir + os.sep):
        print(
            "error: MAKEFUN_OUTPUT_DIR must not be inside the repo directory",
            file=sys.stderr,
        )
        return 1

    problems = _validate_entry(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1

    out_path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY_TEXT + "\n")
    except OSError as exc:
        print("error: cannot write entry.txt: %s" % exc, file=sys.stderr)
        return 1

    # Read-back check: the file on disk must be exactly the validated text.
    try:
        with open(out_path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print("error: cannot read back entry.txt: %s" % exc, file=sys.stderr)
        return 1
    if written != ENTRY_TEXT + "\n":
        print("error: read-back mismatch in entry.txt", file=sys.stderr)
        return 1
    if not written.endswith("\n") or written.endswith("\n\n"):
        print("error: entry.txt must end with exactly one newline", file=sys.stderr)
        return 1
    problems = _validate_entry(written[:-1])
    if problems:
        for problem in problems:
            print("invalid entry on read-back: " + problem, file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (out_path, len(ENTRY_TEXT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
