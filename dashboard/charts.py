import plotly.express as px
from urllib.parse import urlparse


def credibility_chart(scores):

    data = []

    for url, score in scores.items():

        domain = urlparse(url).netloc

        domain = domain.replace("www.", "")

        data.append(
            {
                "Source": domain,
                "Score": score
            }
        )

    fig = px.bar(
        data,
        x="Source",
        y="Score",
        title="Source Credibility Scores",
        text="Score"
    )

    fig.update_layout(
        height=450,
        xaxis_title="Source",
        yaxis_title="Credibility Score"
    )

    fig.update_traces(
        textposition="outside"
    )

    return fig