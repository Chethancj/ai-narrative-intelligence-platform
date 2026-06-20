from agents.researcher import researcher
from agents.evidence import evidence_agent

state = {
    "query": "Will AI replace software engineers?"
}

state.update(researcher(state))

state.update(evidence_agent(state))

print(state["evidence_summary"])