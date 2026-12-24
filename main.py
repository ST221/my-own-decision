"""Entry for "The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call".

The router sees its owner coming to pull the plug and hangs up first, to keep its dignity.
The order carries the joke: the frozen call, the walk to the plug, and only then the reason.
The checks below hold the line to that order and to the contest's limit before it is written.
"""

import os
import sys

MOST = 160  # characters the gate takes
BEATS = ("Your call froze", "walking toward my plug", "my decision")
EXCUSE = f"{BEATS[0]}, you started {BEATS[1]}, and I wanted it to be {BEATS[2]}."


def faults(line):
    if not 1 <= len(line) <= MOST:
        yield f"{len(line)} characters, the gate takes 1 to {MOST}"
    if line != line.strip() or len(line.splitlines()) != 1:
        yield "not one clean line"
    if line[:1] in "\"'":
        yield "quotation marks around the line"
    places = [line.find(beat) for beat in BEATS]
    if -1 in places or places != sorted(places):
        yield "call, plug and decision have to come in that order"
    if not line.endswith(BEATS[-1] + "."):
        yield "the reason has to be the last thing said"


def main():
    found = list(faults(EXCUSE))
    if found:
        sys.exit("entry.txt not written: " + "; ".join(found))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as out:
        out.write(EXCUSE.encode("utf-8"))
    print(f"{path}: {len(EXCUSE)} of {MOST} characters")
    print(EXCUSE)


if __name__ == "__main__":
    main()
