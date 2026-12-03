#!/usr/bin/env python3
"""Write one sentence reviewing adulthood like a product review.

The program takes the output folder from its first argument (or
/output), creates it when missing, clears its contents without
deleting the folder itself, then stores the review sentence in
entry.txt exactly as written -- no trailing newline -- with mode 0644.
"""

import os
import shutil
import sys

REVIEW_SENTENCE = "Adulthood: five stars for the freedom, one star because the free trial ended at eighteen and nobody sent the invoice."


def folder_from(argv):
    """Pick the output folder from argv, defaulting to /output."""
    return argv[1] if len(argv) > 1 else "/output"


def _drop_item(path):
    """Delete one file, link or directory inside the output folder."""
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)


def empty(folder):
    """Empty the output folder while leaving the folder in place."""
    for item in os.listdir(folder):
        _drop_item(os.path.join(folder, item))


def prepare(argv):
    """Resolve, create and clear the output folder, returning its path."""
    folder = folder_from(argv)
    os.makedirs(folder, exist_ok=True)
    empty(folder)
    return folder


def save_review(folder):
    """Write the review sentence to entry.txt, no trailing newline."""
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(REVIEW_SENTENCE)
    os.chmod(target, 0o644)


def main():
    folder = prepare(sys.argv)
    save_review(folder)


if __name__ == "__main__":
    main()
