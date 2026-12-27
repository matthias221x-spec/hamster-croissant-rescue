"""Hamster vs. Croissant: The Wordless Rescue.

The illustration was generated with an image model from a prompt written for
this bounty: a tiny determined hamster dragging a giant croissant across a
cozy kitchen counter, no words anywhere. This program copies the shipped
image to the output path the grader reads.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.jpg")
    size = os.path.getsize(src)
    assert 0 < size <= 1_048_576, f"entry image is {size} bytes, over the 1 MiB gate"
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print(f"rescue in progress: one hamster, one croissant ({size} bytes)")


if __name__ == "__main__":
    main()
