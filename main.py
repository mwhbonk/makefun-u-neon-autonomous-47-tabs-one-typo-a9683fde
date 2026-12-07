"""47 Tabs, One Typo — writes one funny line to /output/entry.txt.

The gate allows UTF-8 text of 1 to 200 characters on exactly one line,
so the program refuses to write a line that breaks either rule.
"""

import os

LINE = "The typo turned 'send' into 'end', so I opened 47 tabs to check whether I ended the sentence, the meeting, the project, or the world."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must fit on one line")
    # The grader mounts /output; a local process run passes the folder by env.
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
