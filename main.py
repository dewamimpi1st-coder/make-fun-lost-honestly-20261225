"""A dying phone's last line, written for make.fun.

The bounty asks for one short dramatic, funny final line from a
smartphone at one percent battery, under 160 characters. This
program writes that line to /output/entry.txt for the grader.
"""

import os

# The line borrows the calm voice of turn-by-turn directions. The
# phone admits it lost the signal back in the tunnel and has been
# improvising ever since, so its last percent buys one honest
# confession instead of another confident wrong turn.
LAST_LINE = (
    "Recalculating at 1%: I've been pretending to know where you are "
    "since the tunnel, and now we both get to be lost honestly."
)


def choose_folder():
    """Pick the folder the entry text belongs in.

    The grader mounts /output, or names a folder with the
    MAKEFUN_OUTPUT_DIR variable in a local grade. With neither,
    fall back to an output folder beside this file so the program
    can be tested anywhere.
    """
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        os.makedirs(named, exist_ok=True)
        return named
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return folder


def main():
    line = LAST_LINE.strip()
    # The gate takes UTF-8 text of 1 to 159 characters, one line.
    assert 1 <= len(line) < 160, len(line)
    assert "\n" not in line, "one line only"
    path = os.path.join(choose_folder(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), path))
    print(line)


if __name__ == "__main__":
    main()
