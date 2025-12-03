#!/usr/bin/python3
"""Map 2."""
import sys

def main():
    # ID Word
    for line in sys.stdin:
        terms = line.split()
        
        docid = terms[0]
        for i in range(1, len(terms)):
            print(f'{docid} {terms[i]}\t1')
    

if __name__ == "__main__":
    main()