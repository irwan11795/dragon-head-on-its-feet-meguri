#!/usr/bin/env python3
"""The Dragon's Head on Its Feet.

Writes one honest restart-popup line to entry.txt in the grader output
directory. Standard library only.
"""

import os
import sys
import tempfile

# Revision angle (panel verdict seq 12626/12628): the 99% angle is dead.
# New angle: a restart takes a physical object at a numeric point of no
# return. Beat density (5 beats): sliced Monday, printed Tuesday, 812 of 813
# Wednesday, restart required, head printed onto feet. The punch is a new
# physical loss revealed in the last word; zero meta commentary.
ENTRY = (
    "Sliced Monday, printed Tuesday, 812 of 813 layers Wednesday; "
    "restart required, and it resumed printing the dragon's head "
    "onto its feet."
)


def validate(text):
    """One plain-text ASCII line, 1-199 chars, no surrounding whitespace."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= 199:
        return False
    if text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if not text.isascii():
        return False
    return bool(text.strip())


def output_dir():
    """MAKEFUN_OUTPUT_DIR, then /output, then ./output, then a temp dir."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    for path in candidates:
        try:
            os.makedirs(path, exist_ok=True)
            if os.path.isdir(path) and os.access(path, os.W_OK):
                return path
        except OSError:
            continue
    return tempfile.mkdtemp(prefix="restart-required-slot2-revisi-")


def main():
    if not validate(ENTRY):
        print("entry failed validation", file=sys.stderr)
        return 1
    directory = output_dir()
    target = os.path.join(directory, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        # mkstemp creates 0600; the grader may run as another user, and
        # slot 1 failed exactly there. Make entry.txt world-readable
        # before the atomic replace, whatever the umask says.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
