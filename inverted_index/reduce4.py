#!/usr/bin/env python3
"""Reduce 4."""
import sys
import itertools


def reduce_one_group(_, group):
    """Reduce one group."""
    # Change group to list so we can iterate through it multiple times
    group = list(group)

    # Calculate normalization factor
    normalization_fac = 0
    for line in group:
        docid, term, idf_k, frequency = line.split()
        normalization_fac += (float(idf_k) * float(frequency)) ** 2

    for line in group:
        #refactor output
        docid, term, idf_k, frequency = line.split()
        print(term, idf_k, docid, frequency, normalization_fac)
        # docid, term, idf_k, frequency, norm_sum 


def keyfunc(line):
    """Return the key from a TAB-delimited key-value pair."""
    return line.partition("\t")[0]


def main():
    """Divide sorted lines into groups that share a key."""
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(key, group)


if __name__ == "__main__":
    main()