from pathlib import Path


def write_if_safe(path, content):
    # Normalize path and ensure content is text (or handle bytes consistently)
    target = Path(path)

    # Atomic exclusive creation ('x'): fails with FileExistsError if target already
    # exists at open time, avoiding the check-then-open TOCTOU race window.
    with open(target, "x", encoding="utf-8") as fh:
        fh.write(content)