#!/usr/bin/python3
"""Reduce 0."""
import sys
import os

def main():
    count = 0
    for line in sys.stdin:
        count += 1
    print(count)

if __name__ == "__main__":
    main()