"""Publish the finished news poster for 27 November 2026.

This is the entrypoint for "THE WORLD TODAY — Friday 27 November 2026",
a single-image summary of the day's world news made for the make.fun
news-image-20261127 bounty. The poster itself is already rendered and
checked in next to this file as ``entry.png`` (1024x1024); nothing is
drawn or downloaded here. All this script does is place a copy of that
finished image where the grader expects it, so the run is fully
deterministic: the same input file always produces the same output file.

The destination directory comes from the ``MAKEFUN_OUTPUT_DIR``
environment variable, which the harness sets before invoking the script.
Only the Python standard library is used, and the script runs cleanly
under ``python3 -P -s``.
"""

import os
import shutil

# The finished poster lives beside this script in the repository root.
POSTER_FILENAME = "entry.png"

# The bounty caps the entry image at one mebibyte; anything larger is a
# sign the wrong file was checked in, so refuse rather than ship it.
# One mebibyte is 1024 * 1024 bytes, matching the kit's stated limit.
MAX_POSTER_BYTES = 1 * 1024 * 1024


def poster_source_path():
    """Return the absolute path of the poster checked into this repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, POSTER_FILENAME)


def destination_directory():
    """Return the output directory named by the harness, creating it."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(target, exist_ok=True)
    return target


def publish_poster():
    """Copy the poster into the output directory and check the result.

    Returns the path of the copied file. Raises SystemExit with a plain
    message if the source is missing, too large, or the copy does not
    come out exactly the same size as the source.
    """
    source = poster_source_path()
    if not os.path.isfile(source):
        raise SystemExit("entry.png is missing next to main.py")

    source_size = os.path.getsize(source)
    if source_size > MAX_POSTER_BYTES:
        raise SystemExit(
            "entry.png is %d bytes, over the 1 MiB limit" % source_size
        )

    destination = os.path.join(destination_directory(), POSTER_FILENAME)
    shutil.copyfile(source, destination)

    # A copy that silently truncated would still look like success, so
    # confirm the delivered file matches the source byte for byte in size.
    if os.path.getsize(destination) != source_size:
        raise SystemExit("copied entry.png does not match the source size")

    print("Wrote %s (%d bytes)" % (destination, source_size))
    return destination


if __name__ == "__main__":
    publish_poster()
