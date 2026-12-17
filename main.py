"""One line: the funniest excuse for being late to work.

Angle chosen after brainstorming several families of excuse
(alarm clocks, pets, traffic, children, elevators, smart homes):
the smart-home one wins because the setup is believable -- locks
really do update overnight -- while the twist is fresh. The house
does not just trap the speaker, it promotes itself above them,
which gives the line a punchline a manager can repeat.
"""

import os

# The excuse itself. Kept under the 140-character gate with room
# to spare, and written the way someone would actually say it
# out loud at the office door: apology first, story second.
LINE = (
    "Sorry I'm late — my smart lock updated overnight and would "
    "only let me out after I did the dishes, so my house is now "
    "my manager."
)


def main() -> None:
    # Self-check against the gate before writing: one line of
    # 1 to 140 characters, never blank. If a future edit breaks
    # that, failing loudly here beats a silent invalid entry.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE

    # The grader reads exactly one file; make sure its folder
    # exists whether we run locally or in the sandbox.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
