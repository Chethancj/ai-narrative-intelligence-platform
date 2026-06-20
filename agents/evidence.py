from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile")


def evidence_agent(state):

    sources = state["sources"]

    context = ""

    for source in sources:
        context += f"""
Title: {source['title']}
Content: {source['content']}

"""

    prompt = f"""
You are an intelligence analyst.

Review the following sources and provide:

1. Key supporting arguments
2. Key opposing arguments
3. Important facts
4. Areas of uncertainty

Sources:

{context}

Return a concise report.
"""

    response = llm.invoke(prompt)

    return {
        "evidence_summary": response.content
    }