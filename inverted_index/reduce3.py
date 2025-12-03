#!/usr/bin/python3
"""Reduce 3."""
import sys
import math
import itertools

def reduce_one_group(key, group, total_document_count):
    """Reduce one group."""
    grouplist = list(group)
    doc_count = len(grouplist)   
    
    idfk = math.log10(float(total_document_count) / float(doc_count))

    for line in grouplist:
        docid = line.strip().split()[2]
        freq = line.strip().split()[1]
        word = line.strip().split()[0]
        # print(line.strip())
        # print(freq)
        print(f"{docid} {word} {idfk} {freq}")

        

def keyfunc(line):
    """Return the key from a TAB-delimited key-value pair."""
    return line.partition("\t")[0]

def main():
    with open("total_document_count.txt", "r") as file:
        total_document_count = int(file.read().strip())

    # Print the value to verify
    # print("Total Document Count:", total_document_count)

    for key, group in itertools.groupby(sys.stdin, keyfunc):
        key = key.replace("\n", "")
        # print(key, group)
        key = key.strip()
        
        reduce_one_group(key, group, total_document_count)
        
     
if __name__ == "__main__":
    main()