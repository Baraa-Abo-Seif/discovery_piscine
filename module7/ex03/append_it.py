#!/usr/bin/env python3
import sys

args = sys.argv[1:]
if not args:
    print("none")
else:
    for arg in args:
        if arg.find("ism", max(0, len(arg) - 3)) == -1:
            print(f"{arg}ism")
