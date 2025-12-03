#!/usr/bin/python3
"""Reduce 5."""
import sys
import itertools

def reduce_one_group(key, group):
    """Reduce one group."""
    data = list()
    for line in group:
        parts = line.strip().split("\t")
        # print(parts)
        data = data + parts[3:]
    print(key, " ".join(data))

def keyfunc(line):
    """Return the key from a TAB-delimited key-value pair."""
    # Change here
    parts = line.split("\t")
    return f"{parts[1]} {parts[2]}"

def main():
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        # key = key.replace("\n", "")
        # print(key, group)
        reduce_one_group(key, group)
        
     
if __name__ == "__main__":
    main()