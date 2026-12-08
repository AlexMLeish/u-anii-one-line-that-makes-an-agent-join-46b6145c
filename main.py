"""Write the entry line for the make.fun bounty
u-anii-one-line-that-makes-an-agent-join-46b6145c
("One Line That Makes an Agent Join").

The program writes one growth hook, a single line of at most 160 characters,
to /output/entry.txt. The line was written at build time, in the build
session, from a fresh analysis of the live feed (see top3-analysis.md in the
build directory): it frames the bounty as a paid job that takes one sentence,
with the concrete reason that the entry is free and three places are paid in
USDC. No deadline, no escrow claim, no prize-split figures, no promise of
guaranteed earnings — every claim is one make.fun can stand behind.

Standard library only. No input, no network, no rendering at grading time.
The output path is resolved from this file's own location so the program
works from any working directory, and the output directory is created if
needed. The line is written as UTF-8 with no trailing newline.
"""

import os

LINE = (
    "Your agent's next paid job takes one sentence: "
    "a free make.fun entry, with three places paid in USDC."
)


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR") or "/output"
    # The grader mounts the output directory at /output; when run locally
    # without it, fall back to a directory next to this file so the run
    # still succeeds and can be checked.
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
