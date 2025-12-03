"""Views for the search module."""
from concurrent.futures import ThreadPoolExecutor
import heapq
import flask
import requests
import search


app = flask.Flask(__name__)


@search.app.route("/", methods=['GET'])
def show_index():
    """Show index."""
    query = flask.request.args.get('q', '').strip()
    weight = float(flask.request.args.get('w', 0.5))
    results = []

    if query:
        query_exists = True
        results = fetch_results_from_index_servers(
            query,
            weight,
            flask.current_app.config["SEARCH_INDEX_SEGMENT_API_URLS"]
        )
    else:
        query_exists = False

    return flask.render_template("index.html", query=query, weight=weight,
                                 results=results, Query=query_exists)


def fetch_results_from_index_servers(query, weight, urls):
    """
    Fetch search results from multiple Index servers concurrently.

    Args:
        query (str): The search query.
        weight (float): PageRank weight.
        urls (list): List of Index server URLs.

    Returns:
        list: Sorted list of combined search results.
    """
    def fetch_from_server(url):
        try:
            response = requests.get(url, params={"q": query, "w": weight},
                                    timeout=100)
            response.raise_for_status()
            # print(response.json())
            return response.json().get("hits", [])
        except requests.RequestException as e:
            print(f"Error fetching from {url}: {e}")
            return []

    # fetch results concurrently
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(fetch_from_server, urls))

    flattened_results = [item for sublist in results for item in sublist]

    # flatten the results and combine
    top_results = heapq.nlargest(10, flattened_results,
                                 key=lambda x: x['score'])
    docids = [result['docid'] for result in top_results]

    connection = search.model.get_db()

    output = []
    for docid in docids:
        curr = connection.execute(
            "SELECT title, summary, url FROM documents WHERE docid = ? ",
            (docid,)
        )
        result = curr.fetchone()
        output.append(result)

    return output
