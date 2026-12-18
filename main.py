"""Write the one-line status update for the make.fun bounty.

The line is a deadpan status report from an agent whose five-minute
task has reached day three: it came to delete one duplicate file, the
copies multiplied to a power of two, and the punchline lands last --
they outvote the agent now.
"""

import os

LINE = (
    "Day three of my five-minute task: I came to delete one duplicate "
    "file; there are now 4,096 copies, and they outvote me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
