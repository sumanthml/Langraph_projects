from src.graph import sentinel_app

def run_sentinel(text: str):
    print(f"\n--- Processing Review: {text[:50]}... ---")
    initial_state = {"review_text": text}
    
    # Run the graph
    result = sentinel_app.invoke(initial_state)
    
    print(f"📊 Sentiment: {result['sentiment']} ({result['confidence']:.2%})")
    print(f"⚠️ Priority: {result['action_priority']}")
    print(f"💬 Final Response: {result['generated_response']}")

if __name__ == "__main__":
    # Test with a positive review
    run_sentinel("The book was wonderful, I loved the characters!")
    
    # Test with a negative review (High Priority)
    run_sentinel("Terrible quality. The pages were torn and the delivery was late. Disappointed.")