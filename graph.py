from langgraph.graph import StateGraph, END

from state import IntelligenceState

from agents.researcher import researcher
from agents.evidence import evidence_agent
from agents.credibility import credibility_agent
from agents.narrative import narrative_agent
from agents.report import report_agent


workflow = StateGraph(IntelligenceState)

workflow.add_node("researcher", researcher)
workflow.add_node("evidence", evidence_agent)
workflow.add_node("credibility", credibility_agent)
workflow.add_node("narrative", narrative_agent)
workflow.add_node("report", report_agent)

workflow.set_entry_point("researcher")

workflow.add_edge("researcher", "evidence")
workflow.add_edge("evidence", "credibility")
workflow.add_edge("credibility", "narrative")
workflow.add_edge("narrative", "report")
workflow.add_edge("report", END)

graph = workflow.compile()