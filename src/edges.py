from src.state import ReviewState

def route_based_on_sentiment(state: ReviewState):
    """
    This is a Conditional Edge. 
    It decides the next node based on the state values.
    """
    if state["action_priority"] == "High":
        return "escalate" # Goes to urgent response agent
    else:
        return "respond"  # Goes to standard thank you agent