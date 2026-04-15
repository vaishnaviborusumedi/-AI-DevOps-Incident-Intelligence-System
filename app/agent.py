from langgraph.graph import StateGraph
from typing import TypedDict
from app.rag import retrieve_docs, generate_rag_answer


# -------------------------------
# Define State
# -------------------------------
class AgentState(TypedDict):
    query: str
    docs: list
    analysis: str
    final_answer: str


# -------------------------------
# Step 1: Retrieve Documents
# -------------------------------
def retrieve_step(state: AgentState):
    docs = retrieve_docs(state["query"])
    return {"docs": docs}


# -------------------------------
# Step 2: Analyze Documents
# -------------------------------
from app.rag import get_llm

def analyze_step(state: AgentState):
    content = "\n\n".join([doc.page_content for doc in state["docs"]])

    prompt = f"""
You are a DevOps SRE expert.

Analyze the following incident data and extract:

1. Key failure patterns
2. Root cause indicators
3. Repeated issues across incidents

Context:
{content}

Return a concise structured analysis.
"""

    client = get_llm()

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return {"analysis": response.choices[0].message.content}


# -------------------------------
# Step 3: Generate Final Answer
# -------------------------------
def generate_step(state: AgentState):
    answer = generate_rag_answer(state["query"])
    return {"final_answer": answer}


# -------------------------------
# Build Agent Graph
# -------------------------------
def build_agent():
    graph = StateGraph(AgentState)

    graph.add_node("retrieve", retrieve_step)
    graph.add_node("analyze", analyze_step)
    graph.add_node("generate", generate_step)

    graph.set_entry_point("retrieve")

    graph.add_edge("retrieve", "analyze")
    graph.add_edge("analyze", "generate")

    return graph.compile()