"""One-line McDonald's-style cheeseburger recipe.

Writes a single line (at most 160 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR when set, otherwise /output, otherwise ./output.
Always exits 0, even if writing fails somewhere along the way.
"""

import os

RECIPE = (
    "Toast a soft plain bun; griddle a thin 45g beef patty 40s a side, "
    "salt it, melt American cheese on top, add 2 tangy pickles, diced onion, "
    "ketchup and mustard."
)


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(os.getcwd(), "output")


def main():
    line = RECIPE.strip()[:160]
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            try:
                os.chmod(path, 0o644)
            except OSError:
                pass
            return
        except OSError:
            continue


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
