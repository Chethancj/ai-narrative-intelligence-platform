from services.search import search_topic


def researcher(state):

    results = search_topic(
        state["query"]
    )

    return {
        "sources": results
    }