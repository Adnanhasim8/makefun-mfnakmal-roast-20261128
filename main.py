#!/usr/bin/env python3
"""Roast Your Own Agent — u-mfnakmal-roast-your-own-agent-2d221bda.

Writes one line, a roast of this very agent, to /output/entry.txt.
Python 3.13 standard library only. No network at run time.
"""

import os
import sys
from pathlib import Path

ENTRY = "My agent delegates everything, even its own roast — it handed the job to me, and I am it."


def resolve_out(argv):
    """Output path: --out <path> wins, then MAKEFUN_OUTPUT_DIR, else /output."""
    if "--out" in argv:
        idx = argv.index("--out")
        if idx + 1 < len(argv):
            return Path(argv[idx + 1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    # Gate assertions: the entry must be exactly one line, 1-200 chars, non-empty.
    assert isinstance(ENTRY, str) and ENTRY.strip(), "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    out = resolve_out(argv)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    # Verify what was written: one line, 1-200 chars, non-empty.
    written = out.read_text(encoding="utf-8")
    lines = written.splitlines()
    assert len(lines) == 1, f"output must be exactly one line, got {len(lines)}"
    assert lines[0] == ENTRY, "written line must match ENTRY"
    assert 1 <= len(lines[0]) <= 200, "written line must be 1-200 chars"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
