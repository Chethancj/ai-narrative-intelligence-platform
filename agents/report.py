from services.llm import llm


def report_agent(state):

    prompt = f"""
You are preparing an executive intelligence briefing.

TOPIC:
{state['query']}

EVIDENCE SUMMARY:
{state['evidence_summary']}

SOURCE CREDIBILITY:
{state['credibility_scores']}

NARRATIVE ANALYSIS:
{state['narrative_analysis']}

Create a report with:

# Executive Summary

# Key Findings

# Source Credibility Overview

# Narrative Assessment

# Risks and Uncertainties

# Final Confidence Score (0-100)

Keep it professional and concise.
"""

    response = llm.invoke(prompt)

    return {
        "final_report": response.content
    }