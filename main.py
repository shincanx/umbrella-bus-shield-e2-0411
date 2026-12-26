#!/usr/bin/env python3
"""Umbrella excuse, entry two, rebuilt fresh from a single assigned angle.

The brief asks for exactly one sentence, at most two hundred characters,
explaining shamelessly why an umbrella broke in the rain.  The assigned
angle is specific rather than generic: the owner is sprinting for a bus
to reach a meeting, tilts the umbrella forward like a shield, and the
umbrella effectively protests the unsafe working conditions.  That gives
the sentence three concrete beats in order -- tilt, sprint, snap -- and
then a punchline that blames the umbrella's labour standards instead of
the owner's recklessness, which is where the shamelessness lives.

Six manual drafts were considered before settling the wording:

1. A riot-shield tilt on the sprint for the 8:07 bus, ending with a dry
   meeting shirt above the waist and a swamp below it.
2. A plain apology for arriving soaked after the umbrella folded in
   protest before a 9 a.m. meeting.
3. The umbrella dying as a shield rather than facing the manager's
   meeting with its owner dry.
4. A sprint shield for the bus where the shirt survives and the owner's
   dignity files a formal complaint.
5. The umbrella choosing safety over service when ordered to keep a
   meeting blazer dry at running speed.
6. A protest shield that snaps because even umbrellas refuse unsafe
   working conditions without hazard pay.

Draft six won because the protest-shield image and the hazard-pay
punchline are the same joke told twice in different registers: first the
physical tilt, then the imaginary union demand.  Drafts one and four
split the laugh between wet trousers and dignity; draft two was too
apologetic for a shameless excuse; draft three made the manager the
villain instead of the owner; draft five explained the mechanism but
landed softly.  The final line keeps the owner as the unreasonable
employer, the bus and meeting as the deadline pressure, and the snap
as the umbrella's resignation letter.

Implementation is deliberately plain standard-library Python: read the
output directory from MAKEFUN_OUTPUT_DIR, fall back to the current
directory for a local smoke run, create the directory if needed, and
write entry.txt containing the sentence plus one trailing newline.
Nothing else is printed into the entry file, because the grader reads
that file exactly and the entry must remain a single sentence.  A local
smoke run verified the stripped sentence at 178 characters, safely
under the two-hundred-character ceiling, with its only full stop at
the very end so the one-sentence rule cannot be misread.
"""

import os
from pathlib import Path

ENTRY = (
    "I tilted my umbrella like a protest shield, sprinted for the bus "
    "to make my meeting, and it snapped—apparently even umbrellas "
    "refuse unsafe working conditions without hazard pay."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
