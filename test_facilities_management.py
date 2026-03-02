#!/usr/bin/env python3
"""Test script for facilities and management questions"""

from chatbot import Chatbot

if __name__ == "__main__":
    bot = Chatbot()

    
    # Test facility and management questions
    test_questions = [
        "Who is the principal?",
        "Tell me about the facilities",
        "What are the management details?",
        "What is the building infrastructure?",
        "Does the school have parking?",
        "What is the technology infrastructure?",
        "Are there safety measures?",
        "What about power backup?",
        "Tell me about hostel facilities",
        "What is the organizational structure?",
        "Where are the admin offices?",
        "What are the school policies?",
        "Tell me about the vision and mission",
        "What lab equipment is available?",
        "Is the campus accessible for disabled students?",
        "What is the waste management system?"
    ]
    
    print("\n" + "="*70)
    print("🏫 FACILITIES & MANAGEMENT TEST")
    print("="*70)
    
    for question in test_questions:
        response = bot.get_response(question)
        print(f"\n👤 Q: {question}")
        print(f"🤖 A: {response[:150]}..." if len(response) > 150 else f"🤖 A: {response}")
    
    print("\n" + "="*70)
    print("✅ Test Complete!")
    print("="*70)
