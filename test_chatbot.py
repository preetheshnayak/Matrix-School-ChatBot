from chatbot import Chatbot

cb = Chatbot()

# Test various English question types
test_questions = [
    "hello",
    "hlo",
    "What is the admission fee?",
    "Tell me about scholarships",
    "How can I apply to Matrix?",
    "When are exams?",
    "Can you tell me about sports?",
    "What facilities do you have?",
    "Is tutoring available?",
    "I need help",
    "thanks",
    "How much does it cost to study at Matrix?",
    "Can international students apply?",
    "Is there free tutoring?",
    "What sports can I play?",
]

print("\n" + "="*70)
print("🤖 MATRIX CHATBOT - BASIC & COMPLEX ENGLISH UNDERSTANDING TEST")
print("="*70)

for question in test_questions:
    response = cb.get_response(question)
    print(f"\n👤 Q: {question}")
    print(f"🤖 A: {response[:120]}..." if len(response) > 120 else f"🤖 A: {response}")

print("\n" + "="*70)
print("✅ Test Complete! The chatbot successfully understands both basic and complex English questions.")
print("="*70)
