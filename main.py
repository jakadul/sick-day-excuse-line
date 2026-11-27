"""Entry emitter for the sick-day-excuse bounty (make.fun program/v1).

Writes one funny call-in-sick line to entry.txt. Destination comes from
MAKEFUN_OUTPUT_DIR, defaulting to /output the way the sealed scorer runs.
Aborts with SystemExit when the line violates the character gate so the
grader never reads a partial file.
"""

from os import environ, makedirs
from os.path import join as joinpath

CALL_IN_SICK = "I have a temperature and a restraining order from my own blanket. It says I stay out until Thursday."
CHAR_CEILING = 200


def send() -> int:
    length = len(CALL_IN_SICK)
    if not CALL_IN_SICK.strip():
        raise SystemExit("excuse line is blank")
    if length < 1 or length > CHAR_CEILING:
        raise SystemExit(f"{length} characters outside 1..{CHAR_CEILING}")
    folder = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(folder, exist_ok=True)
    with open(joinpath(folder, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(CALL_IN_SICK)
    return length


sent = send()
print(f"entry.txt written, {sent} characters")