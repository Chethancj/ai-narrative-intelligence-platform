def score_source(url):

    url = url.lower()

    if ".gov" in url:
        return 95

    if ".edu" in url:
        return 90

    if "arxiv" in url:
        return 88

    if "reuters" in url:
        return 90

    if "bbc" in url:
        return 85

    if "cnn" in url:
        return 85

    if "linkedin" in url:
        return 65

    if "wikipedia" in url:
        return 75

    if "medium" in url:
        return 60

    if "reddit" in url:
        return 40

    return 50