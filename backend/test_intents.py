#!/usr/bin/env python3
"""
Test script for the intent classification LangGraph
"""

from test_langgraph import compiled_graph

def test_intents():
    """Test different intent classifications"""
    
    test_cases = [
        ("Where is my order?", "Order lookup"),
        ("What is your refund policy?", "FAQ"),
        ("I am very angry about this!", "Escalation"),
        ("Tell me a joke", "Fallback"),
        ("I want to cancel my order", "Escalation"),
        ("How do I track my package?", "Order lookup"),
        ("What are your shipping policies?", "FAQ"),
        ("Hello, how are you?", "Fallback")
    ]
    
    print("🧪 Testing Intent Classification")
    print("=" * 50)
    
    for message, expected_intent in test_cases:
        print(f"\n📝 Message: {message}")
        try:
            result = compiled_graph.invoke({"message": message})
            print(f"✅ Response: {result['reply'][:100]}{'...' if len(result['reply']) > 100 else ''}")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_intents()

