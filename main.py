# The Microwave's Best Excuse — make.fun entry
# One line, at most 280 characters: the excuse the microwave offers when
# the food comes out cold but the plate has been turning the whole time.
# The program writes the final line to entry.txt inside the output
# directory given by MAKEFUN_OUTPUT_DIR (or a local output/ folder when
# run by hand). It is deterministic, uses no network, and never removes
# the output directory itself. The line is 104 characters long, one line
# only, with no trailing newline, well inside the 280-character gate.

import os

LINE = "I spun the plate for a full minute, but heating was never in my job description \u2014 check with management."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
