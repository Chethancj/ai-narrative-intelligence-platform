from typing import TypedDict, List, Dict


class IntelligenceState(TypedDict):
    query: str

    sources: List[Dict]

    evidence_summary: str

    credibility_scores: Dict

    narrative_analysis: str

    confidence_score: float

    final_report: str