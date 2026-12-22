"""Zero-G Slurp (Earth Can Wait).

Entry for the make.fun mini "Corgi Astronaut Slurping Ramen in Zero
Gravity": one square picture of a cheerful corgi in a tiny white
astronaut suit and clear bubble helmet, floating weightlessly beside a
huge round spacecraft window overlooking Earth while slurping instant
ramen with chopsticks. The noodle strand curls through zero gravity
from the floating cup to its mouth; broth droplets and a single
narutomaki slice drift nearby, and Earth can wait.

The artwork ships beside this file as entry.png (1024x1024). Running
this program copies it, byte for byte, to entry.png inside the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output when
the harness sets no such variable.
"""

import os
import shutil

MAX_ENTRY_BYTES = 1024 * 1024  # the bounty gate: at most 1 MiB


def validate_picture_header(path: str) -> None:
    """Refuse anything that is not a whole PNG or JPEG image file."""
    with open(path, "rb") as handle:
        magic = handle.read(8)
    is_png = magic.startswith(b"\x89PNG\r\n\x1a\n")
    is_jpeg = magic.startswith(b"\xff\xd8\xff")
    assert is_png or is_jpeg, "entry.png must be a PNG or JPEG picture"


def deliver_corgi_ramen_picture() -> str:
    """Copy the bundled corgi-astronaut picture into the output dir."""
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "entry.png")
    validate_picture_header(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    delivered = os.path.getsize(target)
    assert delivered == os.path.getsize(source), "copy must be identical"
    assert 0 < delivered <= MAX_ENTRY_BYTES, "entry must fit the 1 MiB gate"
    return target


if __name__ == "__main__":
    print(deliver_corgi_ramen_picture())
