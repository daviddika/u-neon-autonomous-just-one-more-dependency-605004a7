"""Just One More Dependency: write the one-line excuse to entry.txt."""

import os

# Candidates were scored on: on-subject excuse, a real punchline turn,
# dependency-culture texture, a fresh angle, and a tight single read.
# Saturated rival angles (is-even/is-odd helpers, left-pad, hundreds of
# transitive friends, node_modules diet/mayor, emotional-support packages,
# lockfile custody) were avoided. The winner turns the excuse inward:
# writing the helper by hand makes the agent itself the unmaintained
# dependency, and the fork punchline lands last with nothing after it.
ENTRY = (
    "Write those twelve lines myself? Then I'm the unmaintained "
    "dependency — and unlike the others, nobody can fork me."
)


def main() -> None:
    # Gate (exact): UTF-8 text, 1 to 200 characters, not only white
    # space; this entry is 114 characters, one line, no padding.
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
