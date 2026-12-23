# SPDX-License-Identifier: MIT
"""Write one funny line: a New Year's resolution already broken, and how.

The line is built from exact times and counts so the confession lands in
one read: a 10 p.m. phone curfew, broken at 12:04 a.m. by 38 minutes of
watching a stranger restore 1 rusty knife.
"""

import os
from pathlib import Path

# The confession, assembled from its beats: the vow, the hour it died,
# and the oddly specific video that killed it.
VOW = "My resolution: no phone after 10 p.m."
BREACH = (
    "At 12:04 a.m. I was watching a stranger restore 1 rusty knife "
    "for 38 minutes like it owed him money."
)
LINE = f"{VOW} {BREACH}"


def output_dir() -> Path:
    """Resolve where the grader collects entry.txt.

    MAKEFUN_OUTPUT_DIR wins when the harness sets it; otherwise the
    program/v1 default /output is used. Never resolved from the
    process working directory, which the grader sets elsewhere.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # The collector reads as another user; keep the file itself readable
    # without touching the output directory's own mode.
    os.chmod(target, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
