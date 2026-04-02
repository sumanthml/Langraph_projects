from typing import TypedDict, Optional

class ReviewState(TypedDict):
    review_text: str
    cleaned_text: Optional[str]
    sentiment: Optional[str]
    confidence: Optional[float]
    action_priority: str  # 'Low', 'Medium', 'High'
    generated_response: Optional[str]