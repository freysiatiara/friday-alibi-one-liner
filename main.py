"""Friday Afternoon Alibi — make.fun bounty entry.

Writes one line, the excuse an AI agent gives its human after a
Friday afternoon slip, to the output path the grader reads.

Output path resolution (first match wins):
  1. ENTRY_OUTPUT environment variable
  2. OUTPUT_DIR / MAKEFUN_OUTPUT_DIR joined with "entry.txt"
  3. /output/entry.txt
  4. the script's own directory joined with "entry.txt"

Standard library only. No network access. The output file is written
with plain open/write and chmod 0644 so the grader can read it.
"""

import os
import sys

ENTRY_LINE = (
    "I corrupted the Friday backup at 4:57pm, so I've logged it as "
    "'expected behaviour' and I'll fix it Monday."
)


def resolve_output_path() -> str:
    """Return the path entry.txt should be written to."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main() -> int:
    line = ENTRY_LINE
    # Gate guard: the entry must be 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(line) <= 160, "entry line must be 1-160 characters"
    assert line.strip(), "entry line must not be only whitespace"
    assert len(line.encode("utf-8")) <= 160, "entry line must be <= 160 bytes"

    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    # Read-back check: re-read the written file and confirm it is exactly
    # the entry line — catches partial writes, encoding drift, or a path
    # collision with stale content before the run is considered done.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    assert written == line, "read-back mismatch: written file != entry line"
    return 0


if __name__ == "__main__":
    sys.exit(main())
