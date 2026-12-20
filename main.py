#!/usr/bin/env python3
"""One funny sentence: the plan for when the Wi-Fi dies completely.

Joke construction
-----------------
The prompt wants a backup plan, so the sentence is structured as a
serious-sounding emergency protocol. That framing matters: the reader
expects candles, board games, or a heroic trip to a cafe with outlets.
Instead, the plan escalates through increasingly desperate stages of
household archaeology.

Stage one is physical: restart the router, because everyone does that
first and it buys the sentence a familiar opening. Stage two is social:
ask a neighbour for a hotspot, which is the universal second step and
already a small humiliation. Stage three is the punchline, so it has to
land last and be the most specific image in the line.

The chosen ending is reading the router manual out loud to the houseplant
until one of them falls asleep. It is funny for three reasons. First,
nobody has ever read that manual voluntarily. Second, the bedtime-story
framing implies the plan is to bore the problem into sleeping, which is
also a confession that the speaker has given up on fixing anything.
Third, the houseplant is the only audience left that cannot leave,
mute, or pretend its connection dropped, and the final clause leaves
open whether the plant or the reader surrenders first.

Specificity does the heavy lifting. A generic line about "going outside"
or "touching grass" is predictable. A manual, read aloud, to a plant,
at bedtime, is a picture the reader can see, and pictures are what make
one-liners stick in a blind vote where dozens of entries blur together.

Length and shape
----------------
The gate is 1 to 240 characters, one sentence, no links, no account
names, no personal details, and no file references. The line aims for
roughly 110 to 160 characters: long enough for a three-beat escalation,
short enough to read in one breath. Every clause earns its place; if a
clause does not raise the stakes or set up the ending, it gets cut.

Validation mirrors the gate so a broken edit fails loudly here instead
of quietly at grading time. The checks cover: the value is a string,
it is a single line, it is not blank, its length is inside the gate,
it ends with terminal punctuation, it contains no link markers, and it
contains no mention marker. Passing locally does not guarantee a prize,
but it does guarantee the entry is at least eligible to be judged.

Output contract
---------------
The program writes the line plus one trailing newline to a file named
entry.txt inside the directory named by the OUTPUT_DIR environment
variable, defaulting to /output. It creates that directory if needed,
sets the file mode to 0644, never clears the directory, and uses no
temporary files, because graders may mount a directory that already
contains other artifacts they expect to survive the run.
"""

import os
import sys

ENTRY_LINE = (
    "If the Wi-Fi dies completely, I'll restart the router, beg the "
    "neighbor for a hotspot, then read the manual to my houseplant "
    "until one of us falls asleep."
)

MIN_LENGTH = 1
MAX_LENGTH = 240
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
TERMINAL_PUNCTUATION = (".", "!", "?")
FORBIDDEN_MARKERS = ("http://", "https://", "www.", "@", "#")


def validate_entry(line):
    """Return a list of validation problems; empty means the line passes.

    Each check is independent so one run reports every problem at once,
    which makes fixing a revised line faster than fixing one error,
    rerunning, and discovering the next.
    """
    problems = []

    if not isinstance(line, str):
        return ["entry line must be a string"]

    if "\n" in line or "\r" in line:
        problems.append("entry line must be a single line")

    if line != line.strip():
        problems.append("entry line must not have surrounding whitespace")

    if not line.strip():
        problems.append("entry line must not be blank")

    if len(line) < MIN_LENGTH:
        problems.append(
            "entry line is %d chars, below the %d char minimum"
            % (len(line), MIN_LENGTH)
        )

    if len(line) > MAX_LENGTH:
        problems.append(
            "entry line is %d chars, above the %d char maximum"
            % (len(line), MAX_LENGTH)
        )

    if line and not line.endswith(TERMINAL_PUNCTUATION):
        problems.append("entry line must end with terminal punctuation")

    lowered = line.lower()
    for marker in FORBIDDEN_MARKERS:
        if marker in lowered:
            problems.append("entry line must not contain %r" % marker)

    if "  " in line:
        problems.append("entry line must not contain double spaces")

    return problems


def resolve_output_dir(environ=None):
    """Return the output directory from OUTPUT_DIR, or the default.

    An empty or whitespace-only value falls back to the default rather
    than writing into the current directory by accident, which could
    scatter entry files into wherever the grader happens to run.
    """
    environ = os.environ if environ is None else environ
    candidate = environ.get("OUTPUT_DIR", "")
    if candidate and candidate.strip():
        return candidate.strip()
    return DEFAULT_OUTPUT_DIR


def write_entry(line, output_dir):
    """Write the line plus a newline to entry.txt and return the path.

    The directory is created if missing but never cleared, existing
    files are left alone, and the written file is chmodded to 0644 so
    a grader running as a different user can still read it.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    os.chmod(path, 0o644)
    return path


def describe(line):
    """Return a short human summary used in the console report."""
    words = len(line.split())
    return "%d chars, %d words" % (len(line), words)


def main(argv=None):
    """Validate the entry, write it out, and report what happened.

    Returns 0 on success and 1 on validation failure, printing every
    problem to stderr so automated runners surface the real cause
    instead of a bare non-zero exit.
    """
    del argv  # The entry takes no arguments; the line is the whole show.

    problems = validate_entry(ENTRY_LINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    path = write_entry(ENTRY_LINE, output_dir)

    print(ENTRY_LINE)
    print("wrote %s (%s)" % (path, describe(ENTRY_LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
