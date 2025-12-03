#!/usr/bin/python3
"""Map 3."""
import sys

def main():
    # ID Word
    for line in sys.stdin:
        terms = line.split()
        
        docid = terms[0]
        word = terms[1]
        freq = terms[2]
        # for i in range(1, len(terms)):
        print(f'{word}\t{freq} {docid}')
    

if __name__ == "__main__":
    main()