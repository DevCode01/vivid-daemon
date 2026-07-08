#!/usr/bin/env python3
"""$name - $DESC"""
import argparse
import sys


def main():
    parser = argparse.ArgumentParser(description="$DESC")
    parser.add_argument("input", nargs="?", help="Input to process")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")
    args = parser.parse_args()

    if args.verbose:
        print(f"[INFO] $NAME v0.1.0")
        print(f"[INFO] Processing: {args.input or 'stdin'}")

    print("$NAME is ready! Run with --help for usage.")


if __name__ == "__main__":
    main()
