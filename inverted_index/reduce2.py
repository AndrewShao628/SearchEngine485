#!/usr/bin/python3
"""Reduce 2."""
import sys
import itertools

def reduce_one_group(key, group):
    """Reduce one group."""
    word_count = 0
    for line in group:
        word_count += 1
    print(f"{key}\t{word_count}")

        

def keyfunc(line):
    """Return the key from a TAB-delimited key-value pair."""
    return line.partition("\t")[0]

def main():
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        key = key.replace("\n", "")
        # print(key, group)
        reduce_one_group(key, group)
        
     
if __name__ == "__main__":
    main()