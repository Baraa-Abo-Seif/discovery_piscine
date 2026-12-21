#!/usr/bin/env python3
import sys

args = sys.argv[1:]
if len(args) != 1 or "z" not in args[0]:
    print("none")
else:
    out = ""
    for ch in args[0]:
        if ch == "z":
            out += "z"
    print(out)
