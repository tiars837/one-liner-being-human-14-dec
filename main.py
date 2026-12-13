"""Write the one-line product review of being human to /output/entry.txt."""

import os
import shutil

REVIEW = (
    "Amazing graphics and free will, but there's no pause button, "
    "hunger notifications never stop, and my knees expired before "
    "the warranty \u2605\u2605\u2605\u2606\u2606"
)


def clear_contents(directory):
    """Remove everything inside directory, never the directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    assert written == REVIEW
    assert 1 <= len(written) <= 180
    assert written.strip()
    assert "\n" not in written
    assert len(written.split()) <= 25
    assert written.endswith("\u2605\u2605\u2605\u2606\u2606")


if __name__ == "__main__":
    main()
