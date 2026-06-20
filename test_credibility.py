from agents.researcher import researcher
from agents.credibility import credibility_agent

state = {
    "query": "Will AI replace software engineers?"
}

state.update(researcher(state))
state.update(credibility_agent(state))

print(state["credibility_scores"])