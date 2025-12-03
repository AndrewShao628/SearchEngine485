"""Main Module For API."""

import math
import os
import re
import flask
import index

# Global containers for index data
INVERTED_INDEX = {}
PAGERANK = {}
STOPWORDS = set()


def load_index():
    """Load inverted index, PageRank, and stopwords into memory."""
    stopwords_file = "index_server/index/stopwords.txt"
    with open(stopwords_file, "r", encoding="utf-8") as file:
        STOPWORDS.update(file.read().splitlines())

    pagerank_file = "index_server/index/pagerank.out"
    with open(pagerank_file, "r", encoding="utf-8") as file:
        for line in file:
            doc_id, score = line.strip().split(",")
            PAGERANK[doc_id] = float(score)

    index_path = os.getenv("INDEX_PATH", "inverted_index_1.txt")
    path = f"index_server/index/inverted_index/{index_path}"
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()
            term = parts[0]
            idf = float(parts[1])
            docs = parts[2:]
            INVERTED_INDEX[term] = {
                "idf": idf,
                "docs": {
                    docs[i]: (int(docs[i + 1]), float(docs[i + 2]))
                    for i in range(0, len(docs), 3)
                },
            }


@index.app.route("/api/v1/", methods=["GET"])
def help_endpoint():
    """Return a list of available services."""
    context = {
        "hits": "/api/v1/hits/",
        "url": "/api/v1/",
    }
    return flask.jsonify(**context)


@index.app.route("/api/v1/hits/", methods=["GET"])
def search():
    """Return a list of docids and PageRank scores based on searches."""
    query = flask.request.args.get("q", "").strip()
    weight = float(flask.request.args.get("w", 0.5))

    if not query:
        return flask.jsonify(
            {"error": "Query parameter 'q' is required."}), 400

    # Clean and process the query
    query = re.sub(r"[^a-zA-Z0-9 ]+", "", query).casefold()
    terms = [term for term in query.split() if term not in STOPWORDS]

    if not terms:
        return flask.jsonify({"hits": []})

    # Query vector calculation
    calc_query = {term: terms.count(term) for term in terms}
    query_vector = [
        calc_query[term] * INVERTED_INDEX.get(term, {}).get("idf", 0)
        for term in calc_query
    ]
    query_norm = math.sqrt(sum(value ** 2 for value in query_vector))
    query_vector = [value /
                    query_norm for value in query_vector] if query_norm else []

    # Find matching documents
    matching_docs = None
    for term in calc_query:
        if term in INVERTED_INDEX:
            term_docs = set(INVERTED_INDEX[term]["docs"].keys())
            if matching_docs is None:
                matching_docs = term_docs
            else:
                matching_docs = matching_docs & term_docs
        else:
            matching_docs = set()
            break

    if not matching_docs:
        return flask.jsonify({"hits": []})

    # Calculate scores and sort results
    results = []
    for doc_id in matching_docs:
        # Compute document vector and cosine similarity
        doc_vector = [
            (INVERTED_INDEX[term]["docs"][doc_id][0]
             * INVERTED_INDEX[term]["idf"]) /
            math.sqrt(INVERTED_INDEX[term]["docs"][doc_id][1])
            if doc_id in INVERTED_INDEX[term]["docs"] else 0
            for term in calc_query
        ]
        cosine_sim = sum(q * d for q, d in zip(query_vector, doc_vector))

        # Combine cosine similarity with PageRank score
        pagerank_score = PAGERANK.get(doc_id, 0)
        weighted_score = weight * pagerank_score + (1 - weight) * cosine_sim
        results.append({"docid": int(doc_id), "score": weighted_score})

    results.sort(key=lambda result: result["score"], reverse=True)
    return flask.jsonify({"hits": results})
