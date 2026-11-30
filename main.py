"""Deliver the 29 November 2026 front-page image to the output folder.

The artwork is ``entry.png``, shipped in this repository next to this
file.  This program does one job only: it copies that image to the
directory the grader reads from.  It uses the Python standard library
alone (``os`` and ``shutil``), makes no network calls, and changes
nothing about the image bytes.

The destination is ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output`` when that directory exists, otherwise ``./out``.  Only the
copied file is given mode 0644; the destination directory itself is
never chmodded, because it may be owned by another user.
"""

import os
import shutil

IMAGE_NAME = "entry.png"


def source_image_path():
    """Path of the image shipped beside this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, IMAGE_NAME)


def output_dir():
    """Destination folder for the copied image."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "out")


def run():
    """Copy the image and report the result."""
    source = source_image_path()
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    destination = os.path.join(dest_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)
    print("Wrote %s (%d bytes)" % (destination,
                                   os.path.getsize(destination)))


if __name__ == "__main__":
    run()
