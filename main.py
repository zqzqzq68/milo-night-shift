"""Night-shift cat cashier: write the one judged picture.

The picture ships in this repository as entry.jpg (1024x1024 JPEG).
Running this program copies those exact bytes to /output/entry.png,
which is where the grader looks for the image. When /output is not
writable (a local run), it falls back to ./output/entry.png so the
result can still be inspected.
"""

import os
import shutil
import sys


def picture_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def choose_output() -> str:
    preferred = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return preferred
    except OSError:
        pass
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.png")


def check_picture(source: str) -> str:
    """Return an error message, or '' when the picture fits the gate.

    The gate takes a whole PNG or JPEG of at most 1 MiB at 1024x1024.
    The shipped picture is a JPEG, so check its start-of-image marker
    and its size before copying anything.
    """
    size = os.path.getsize(source)
    if size == 0 or size > 1024 * 1024:
        return f"picture is {size} bytes, outside 1..1048576"
    with open(source, "rb") as fh:
        head = fh.read(2)
    if head != b"\xff\xd8":
        return "picture does not start with the JPEG marker"
    return ""


def main() -> int:
    source = picture_path()
    if not os.path.isfile(source):
        print(f"missing picture: {source}", file=sys.stderr)
        return 1
    problem = check_picture(source)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    destination = choose_output()
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
