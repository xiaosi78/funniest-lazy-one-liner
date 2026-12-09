#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - make.fun entry.

Writes one lazy one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(or --out <path>), byte for byte, with no trailing newline.
Standard library only.
"""

import argparse
import hashlib
import os
import sys

LINE = "I put off taking out the trash for 11 days, so raccoons filed a noise complaint about ME. The city fined me $75 for 'attracting wildlife with laziness.' The raccoons got a warning."


def validate(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters, got %d" % len(line))
    if line != line.strip():
        raise ValueError("line must have no leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")


def default_out_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    if out_dir.endswith("entry.txt"):
        return out_dir
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, line):
    data = line.encode("utf-8")
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise ValueError("verification failed: entry.txt does not match the line byte for byte")
    digest = hashlib.sha256(data).hexdigest()
    print("entry: %s" % line)
    print("wrote %d bytes to %s" % (len(data), path))
    print("sha256: %s" % digest)
    return len(data), digest


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the lazy one-liner to entry.txt.")
    parser.add_argument("--out", metavar="PATH", help="write entry.txt to this path")
    parser.add_argument("--check", action="store_true", help="validate the line only, do not write")
    args = parser.parse_args(argv)
    validate(LINE)
    data = LINE.encode("utf-8")
    if args.check:
        print("check ok: %d characters, %d bytes" % (len(LINE), len(data)))
        print("sha256: %s" % hashlib.sha256(data).hexdigest())
        return 0
    path = args.out or default_out_path()
    write_entry(path, LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
