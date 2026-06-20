from agents.researcher import researcher
from agents.evidence import evidence_agent
from agents.credibility import credibility_agent
from agents.narrative import narrative_agent
from agents.report import report_agent

state = {
    "query": "Will AI replace software engineers?"
}

state.update(researcher(state))
state.update(evidence_agent(state))
state.update(credibility_agent(state))
state.update(narrative_agent(state))
state.update(report_agent(state))

print(state["final_report"])