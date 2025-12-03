#!/usr/bin/python3
"""Map 0."""
import sys
import os

def main():
    for line in sys.stdin:
        # Count occurrences of `<!DOCTYPE html>` in each line
        # According to spec
        if "<!DOCTYPE html>" in line:
            print("1")

if __name__ == "__main__":
    main()