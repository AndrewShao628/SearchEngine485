#!/usr/bin/env python3
import sys
import bs4
import re

# Load stop words into a set for efficient lookup
def load_stopwords(filepath):
    with open(filepath, "r") as f:
        return set(word.strip() for word in f)

# Clean and tokenize text
def clean_text(text, stopwords):
    # Remove non-alphanumeric characters except spaces
    text = re.sub(r"[^a-zA-Z0-9 ]+", "", text)
    # Convert to lowercase
    text = text.casefold()
    # Split into terms
    terms = text.split()
    # Remove stop words
    terms = [term for term in terms if term not in stopwords]
    return " ".join(terms)

def main():
    stopwords = load_stopwords("stopwords.txt")
    for line in sys.stdin:
        print(clean_text(line, stopwords))

if __name__ == "__main__":
    main()
