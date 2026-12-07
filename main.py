"""One Line, No Mercy: Roast Your Codebase.

Writes a single deterministic roast line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

# Grounded in a real count of the workspace this roast targets:
# 154 folders matching *-build and 535 bundle tarballs sitting
# alongside them, with no reliable marker for which is production.
LINE = (
    "154 *-build folders, 535 tarballs, and no one knows which is prod: "
    "version control here is archaeology, and every layer swears it's final."
)


def main() -> None:
    # Gate guard: one line, 1-180 characters, never blank.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
