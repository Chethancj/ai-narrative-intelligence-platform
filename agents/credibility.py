from services.scorer import score_source


def credibility_agent(state):

    scores = {}

    for source in state["sources"]:

        url = source["url"]

        scores[url] = score_source(url)

    return {
        "credibility_scores": scores
    }