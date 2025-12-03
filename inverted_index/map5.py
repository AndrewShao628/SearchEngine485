#!/usr/bin/python3
"""Map 5."""
import sys

def main():
    # ID Word
    for line in sys.stdin:
        terms = line.split()
        
        docid = int(terms[2]) % 3
        terms.insert(0, str(docid))
        print("\t".join(terms))
        
    

if __name__ == "__main__":
    main()