"""Deliver the 29 November 2026 front-page image to the output folder.

The artwork is ``entry.png``, shipped in this repository next to this
file.  This program does one job only: it copies that image to the
directory the grader reads from.  It uses the Python standard library
alone (``os``, ``shutil`` and ``hashlib``), makes no network calls, and
changes nothing about the image bytes.  After copying, it verifies the
copy byte-for-byte by comparing SHA-256 digests of the source and the
copy, and fails loudly if they differ or if the source image is missing.

The destination is ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output`` when that directory exists, otherwise ``./out``.  Only the
copied file is given mode 0644; the destination directory itself is
never chmodded, because it may be owned by another user.
"""

import hashlib
import os
import shutil

IMAGE_NAME = "entry.png"


def sha256_file(path):
    """SHA-256 hex digest of a file, read in blocks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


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
    """Copy the image, verify the copy, and report the result."""
    source = source_image_path()
    if not os.path.isfile(source):
        raise SystemExit(
            "error: source image %r is missing; cannot deliver entry.png"
            % source)
    source_digest = sha256_file(source)
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    destination = os.path.join(dest_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)
    if sha256_file(destination) != source_digest:
        raise SystemExit(
            "error: copied file %r does not match source %r "
            "(sha256 mismatch); delivery aborted" % (destination, source))
    os.chmod(destination, 0o644)
    print("Wrote %s (%d bytes, sha256 %s)" % (destination,
                                              os.path.getsize(destination),
                                              source_digest))


if __name__ == "__main__":
    run()
