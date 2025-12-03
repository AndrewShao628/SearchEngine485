#!/usr/bin/env python3
"""Map 4."""
import sys

for line in sys.stdin:
    docid, term, idf_k, frequency = line.strip().split()
    print(f"{docid}\t{term} {idf_k} {frequency}")