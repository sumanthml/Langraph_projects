from langgraph.graph import StateGraph, END
from src.state import ReviewState
from src.nodes import analyze_sentiment_node
from src.edges import route_based_on_sentiment

# Define extra simple nodes for the demo
def clean_node(state: ReviewState):
    return {"cleaned_text": state["review_text"].lower().strip()}

def escalate_node(state: ReviewState):
    return {"generated_response": "🚨 URGENT: Our manager has been notified of your experience."}

def standard_response_node(state: ReviewState):
    return {"generated_response": "✨ Thank you for your feedback! We hope to see you again."}

# Build the Graph
workflow = StateGraph(ReviewState)

# 1. Add Nodes
workflow.add_node("cleaner", clean_node)
workflow.add_node("analyzer", analyze_sentiment_node)
workflow.add_node("escalator", escalate_node)
workflow.add_node("standard_responder", standard_response_node)

# 2. Define standard flow
workflow.set_entry_point("cleaner")
workflow.add_edge("cleaner", "analyzer")

# 3. Define Conditional Flow (The 'Smart' part)
workflow.add_conditional_edges(
    "analyzer",
    route_based_on_sentiment,
    {
        "escalate": "escalator",
        "respond": "standard_responder"
    }
)

# 4. Close the graph
workflow.add_edge("escalator", END)
workflow.add_edge("standard_responder", END)

# Compile
sentinel_app = workflow.compile()