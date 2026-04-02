import os
import pickle
from src.state import ReviewState

# Get the absolute path to the 'sentinel_agent' root folder
# This works regardless of where you run the script from
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "sentiment_model.pkl")
TFIDF_PATH = os.path.join(BASE_DIR, "models", "tfidf.pkl")

# Load your 90% accuracy model
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)
with open(TFIDF_PATH, 'rb') as f:
    tfidf = pickle.load(f)
def analyze_sentiment_node(state: ReviewState):
    # Use your existing TF-IDF logic
    vec = tfidf.transform([state['cleaned_text']])
    pred = model.predict(vec)[0]
    prob = model.predict_proba(vec).max()
    
    sentiment = "Positive" if pred == 1 else "Negative"
    priority = "High" if sentiment == "Negative" and prob > 0.8 else "Low"
    
    return {
        "sentiment": sentiment, 
        "confidence": prob,
        "action_priority": priority
    }