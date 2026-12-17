"""Self-incriminating bug-report subject line entry.

Writes one line to /output/entry.txt, phrased as the subject line
of a software bug report whose reporter is plainly the one at
fault. The reporter double-tapped a button labelled 'Pay once' to
make it go faster, then filed a bug because the app charged twice:
the blunder is unmistakable from the line alone, any reader gets it
in one breath, and the turn lands on the last few words. Well
under the 200-character gate.
"""

import os

LINE = (
    "Bug: app charged me twice after I double-tapped 'Pay once' "
    "to make it go faster"
)


def main():
    # Gate self-check before writing: one line, 1 to 200 characters.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise SystemExit("entry line breaks the one-line 200 gate")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
