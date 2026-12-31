#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the original Field Notes 64 starter disk for the catalog."""
import argparse
from pathlib import Path
import c64_basic_media


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', required=True, type=Path)
    args = parser.parse_args()
    listing = Path(__file__).resolve().parents[1] / 'cores/fes-c64/openrom/examples/NOTES.bas'
    with args.image.open('xb') as output:
        output.write(c64_basic_media.disk([listing], 'FIELD NOTES 64'))


if __name__ == '__main__':
    main()
