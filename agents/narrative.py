from services.llm import llm


def narrative_agent(state):

    prompt = f"""
You are an OSINT and Narrative Intelligence Analyst.

Analyze the topic and evidence below.

TOPIC:
{state['query']}

EVIDENCE:
{state['evidence_summary']}

Provide the following sections:

1. Main Narrative
   - What is the dominant story?

2. Supporting Narrative
   - What arguments support the dominant view?

3. Counter Narrative
   - What arguments oppose the dominant view?

4. Public Sentiment
   - Positive, Negative, or Mixed?
   - Explain why.

5. Emerging Themes
   - Important patterns or future implications.

Keep the report concise and professional.
"""

    response = llm.invoke(prompt)

    return {
        "narrative_analysis": response.content
    }