import json
import os
import re
from typing import Dict, List

class Chatbot:
    def __init__(self):
        self.qa_database = self._load_qa_database()
        self.conversation_history = []
        # Common synonyms for better matching
        self.synonyms = {
            'fee': ['cost', 'price', 'charge', 'payment', 'amount', 'tuition', 'expense'],
            'apply': ['apply', 'enroll', 'register', 'admission', 'join', 'admission', 'admit'],
            'exam': ['exam', 'test', 'quiz', 'assessment', 'evaluation', 'paper'],
            'teacher': ['teacher', 'instructor', 'prof', 'professor', 'faculty', 'staff'],
            'library': ['library', 'book', 'study', 'reading'],
            'sports': ['sports', 'game', 'athletics', 'gym', 'exercise', 'physical', 'recreation'],
            'food': ['food', 'eat', 'lunch', 'dinner', 'meal', 'cafeteria', 'cafe', 'canteen'],
            'money': ['money', 'scholarship', 'aid', 'loan', 'grant', 'financial'],
            'help': ['help', 'support', 'assist', 'guidance', 'tutor', 'coach'],
            'schedule': ['schedule', 'time', 'when', 'duration', 'calendar', 'timetable'],
            'student': ['student', 'pupil', 'learner', 'kid', 'child', 'boy', 'girl'],
            'office': ['office', 'department', 'center', 'center', 'room'],
        }
        
    def _load_qa_database(self) -> Dict:
        """Load Q&A database from JSON file"""
        db_path = os.path.join(os.path.dirname(__file__), 'data', 'qa_database.json')
        
        if os.path.exists(db_path):
            with open(db_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return self._get_default_database()
    
    def _get_default_database(self) -> Dict:
        """Return default Q&A database"""
        return {
            "admission": [
                {
                    "keywords": ["admission", "apply", "enroll", "join"],
                    "question": "How do I apply for admission?",
                    "answer": "You can apply for admission through our online portal or visit the admission office. Required documents include: previous academic records, ID proof, and application form. Admission deadlines are typically in June and December."
                },
                {
                    "keywords": ["admission fee", "cost", "tuition"],
                    "question": "What is the admission fee?",
                    "answer": "The admission fee depends on the course and program. Generally, it ranges from $100-$500. You can find specific fees on the admissions page or contact the admissions office for detailed information."
                },
                {
                    "keywords": ["merit", "scholarship", "financial aid"],
                    "question": "Are scholarships available?",
                    "answer": "Yes! We offer merit-based scholarships, need-based financial aid, and special scholarships for outstanding students. Eligibility is based on academic performance, test scores, and financial need. Apply during the admission process."
                }
            ],
            "academics": [
                {
                    "keywords": ["course", "subject", "curriculum", "class"],
                    "question": "What courses are available?",
                    "answer": "We offer a wide range of courses including Mathematics, Science, English, History, Computer Science, and more. For a complete list of courses and course descriptions, visit the academics section of our website or contact the academic office."
                },
                {
                    "keywords": ["grade", "marks", "score", "result"],
                    "question": "How are grades calculated?",
                    "answer": "Grades are based on: Class participation (10%), Assignments (20%), Mid-term exam (30%), Final exam (40%). You can check your grades on the student portal using your login credentials."
                },
                {
                    "keywords": ["attendance", "absent", "class"],
                    "question": "What is the attendance policy?",
                    "answer": "A minimum of 75% attendance is required to sit for final exams. If attendance falls below 75%, you may need to take an incomplete or retake the course. Medical or documented absences may be excused."
                },
                {
                    "keywords": ["exam", "test", "assessment", "quiz"],
                    "question": "When are exams scheduled?",
                    "answer": "Mid-term exams are typically held in the middle of each semester, and final exams at the end. The exact schedule is posted at the beginning of each semester. You can view your exam schedule on the student portal."
                }
            ],
            "campus": [
                {
                    "keywords": ["library", "study", "books"],
                    "question": "What are the library hours?",
                    "answer": "The main library is open Monday-Friday 8 AM to 8 PM, Saturday 9 AM to 6 PM, and Sunday 10 AM to 5 PM. We have computers, study rooms, and a large collection of books and journals. Library cards are free for all students."
                },
                {
                    "keywords": ["sports", "gym", "exercise", "athletics"],
                    "question": "What sports facilities are available?",
                    "answer": "We have a modern gymnasium, basketball courts, soccer field, swimming pool, and tennis courts. All facilities are free for students. Sports clubs and intramural activities are also available."
                },
                {
                    "keywords": ["cafe", "cafeteria", "food", "lunch"],
                    "question": "Are there dining facilities on campus?",
                    "answer": "Yes, we have a main cafeteria and several food courts on campus. Meal plans are available for students. The cafeteria is open from 7 AM to 8 PM. Special dietary requirements can be accommodated."
                },
                {
                    "keywords": ["hostel", "accommodation", "dorm", "housing"],
                    "question": "Is on-campus housing available?",
                    "answer": "Yes, we offer on-campus hostel facilities for both boys and girls. Accommodation is available on a first-come, first-served basis. Applications can be submitted during registration. Hostel fees are included in or separate from tuition depending on the plan."
                }
            ],
            "support": [
                {
                    "keywords": ["tutor", "help", "support", "guidance"],
                    "question": "Is tutoring available?",
                    "answer": "Yes! We offer free tutoring services for all subjects. You can sign up at the tutoring center or through the student portal. Online tutoring is also available. Peer tutoring and group study sessions are regularly organized."
                },
                {
                    "keywords": ["counseling", "mental health", "stress"],
                    "question": "Are counseling services available?",
                    "answer": "We provide free counseling services for all students. Our trained counselors can help with academic stress, personal issues, and career guidance. Appointments can be scheduled at the student support center. All conversations are confidential."
                },
                {
                    "keywords": ["disability", "special needs", "accommodation"],
                    "question": "What accommodations are available for students with disabilities?",
                    "answer": "We are committed to supporting students with disabilities. Accommodations may include extended exam time, note-taking assistance, accessible classrooms, and assistive technology. Contact the disability services office to discuss your needs."
                }
            ],
            "general": [
                {
                    "keywords": ["contact", "phone", "email", "address"],
                    "question": "How can I contact the school?",
                    "answer": "Phone: +1-800-SCHOOL-1 | Email: info@school.edu | Address: 123 Education Lane, Learning City, ST 12345 | You can also visit us during office hours: Monday-Friday, 9 AM to 5 PM."
                },
                {
                    "keywords": ["holiday", "break", "vacation", "schedule"],
                    "question": "What is the academic calendar?",
                    "answer": "The academic year runs from September to May with two semesters. Breaks include: Fall Break (2 weeks), Winter Break (4 weeks), Spring Break (1 week), and Summer (2 months). The full calendar is available on the website."
                },
                {
                    "keywords": ["event", "activity", "club", "social"],
                    "question": "What activities are available?",
                    "answer": "We have numerous clubs, sports teams, cultural groups, and social events. Student council organizes festivals, workshops, and competitions throughout the year. Join any club to enhance your skills and make new friends!"
                },
                {
                    "keywords": ["job", "career", "placement"],
                    "question": "Is career counseling provided?",
                    "answer": "Yes! Our career services office helps with resume building, interview preparation, job search, and internship opportunities. We have partnerships with many organizations for internships and placements. Register with us for job postings."
                }
            ]
        }
    
    def _calculate_similarity(self, text: str, keywords: List[str]) -> float:
        """Calculate advanced similarity score between text and keywords"""
        text_lower = text.lower()
        text_words = set(text_lower.split())
        
        max_score = 0
        
        for keyword in keywords:
            keyword_lower = keyword.lower()
            keyword_words = set(keyword_lower.split())
            
            # Score 1: Direct substring match (highest priority)
            if keyword_lower in text_lower:
                max_score = max(max_score, 1.0)
                continue
            
            # Score 2: Word overlap (check if words from keyword appear in text)
            word_overlap = len(keyword_words & text_words) / len(keyword_words) if keyword_words else 0
            if word_overlap > 0:
                max_score = max(max_score, word_overlap)
            
            # Score 3: Synonym matching
            synonym_score = self._check_synonym_match(text_words, keyword_words)
            if synonym_score > 0:
                max_score = max(max_score, synonym_score)
            
            # Score 4: Fuzzy match for typos
            if self._fuzzy_match(text_lower, keyword_lower):
                max_score = max(max_score, 0.7)
        
        return max_score
    
    def _fuzzy_match(self, text: str, keyword: str) -> bool:
        """Check if text and keyword are similar (for typos)"""
        # Simple fuzzy matching: check if at least 60% of characters match
        if abs(len(text) - len(keyword)) > 4:
            return False
        
        # For short words, require higher similarity
        max_len = max(len(text), len(keyword))
        if max_len < 4:  # Short words like "hi", "gym"
            return text == keyword or text in keyword or keyword in text
        
        matches = sum(1 for a, b in zip(text, keyword) if a == b)
        similarity = matches / max_len
        return similarity >= 0.6
    
    def _check_synonym_match(self, text_words: set, keyword_words: set) -> float:
        """Check if text and keywords have synonym matches"""
        max_synonym_score = 0
        
        for key_word in keyword_words:
            for text_word in text_words:
                # Check if they are direct synonyms
                for synonym_group, synonym_list in self.synonyms.items():
                    if (key_word in synonym_list or key_word == synonym_group) and \
                       (text_word in synonym_list or text_word == synonym_group):
                        max_synonym_score = max(max_synonym_score, 0.8)
        
        return max_synonym_score
    
    def get_response(self, user_message: str, file_context: str = None) -> str:
        """Get chatbot response to user message"""
        user_message_lower = user_message.lower().strip()
        
        print(f"[DEBUG] User message: {user_message}")
        print(f"[DEBUG] User message (lowercase): {user_message_lower}")
        print(f"[DEBUG] File context provided: {bool(file_context)}")
        
        # If file context is provided and user asks about the document
        if file_context and any(word in user_message_lower for word in ['file', 'document', 'image', 'upload', 'text', 'content']):
            return self._respond_with_file_context(user_message, file_context)
        
        # Remove common question words to improve matching
        question_words = ['what', 'how', 'when', 'where', 'why', 'which', 'is', 'are', 'do', 'does', 'can', 'could', 'would', 'tell', 'me', 'about', 'the', 'a', 'an', 'i', 'you', 'your']
        cleaned_message = ' '.join([word for word in user_message_lower.split() if word not in question_words])
        
        print(f"[DEBUG] Cleaned message: {cleaned_message}")
        
        # Check for greetings with flexible matching
        greeting_patterns = {
            'hello': ['hello', 'helo', 'hllo', 'hlo', 'hellow', 'halloo', 'hey', 'heyy', 'howdy'],
            'hi': ['hi', 'hii', 'hiiii', 'hiya', 'sup', 'yo'],
            'thanks': ['thanks', 'thank', 'thankyou', 'thank you', 'thx', 'ty', 'thnx', 'appreciated', 'grateful'],
            'bye': ['bye', 'goodbye', 'byebye', 'see you', 'farewell', 'catch you', 'ta-ta', 'cya'],
            'ok': ['ok', 'okay', 'fine', 'alright', 'great', 'sure'],
            'help': ['help', 'assist', 'support me', 'can you help', 'i need help'],
        }
        
        greeting_responses = {
            'hello': 'Hello! 👋 Welcome to Matrix School chatbot. How can I help you today?',
            'hi': 'Hi there! 👋 I\'m here to assist with any questions about Matrix School.',
            'thanks': 'You\'re welcome! Feel free to ask more questions about Matrix. 😊',
            'bye': 'Goodbye! Have a great day! 👋',
            'ok': 'Great! What would you like to know about Matrix School?',
            'help': 'Of course I can help! Ask me anything about Matrix School - admissions, academics, campus, support, or anything else!',
        }
        
        # Check for greeting matches (both exact and partial)
        for greeting_type, patterns in greeting_patterns.items():
            for pattern in patterns:
                # Only match if it's exact or at word boundary
                if pattern == user_message_lower:
                    return greeting_responses[greeting_type]
                # For patterns like "hi there", "can you help", check with word boundaries
                elif f" {pattern} " in f" {user_message_lower} ":
                    return greeting_responses[greeting_type]
        
        # Search through Q&A database
        best_answer = None
        best_score = 0
        best_match_keywords = None
        
        # Try matching with both original and cleaned message
        for category, questions in self.qa_database.items():
            for qa in questions:
                keywords = qa.get('keywords', [])
                
                # Score with original message
                score1 = self._calculate_similarity(user_message, keywords)
                # Score with cleaned message (removing question words)
                score2 = self._calculate_similarity(cleaned_message, keywords)
                
                # Use the higher score
                score = max(score1, score2)
                
                print(f"[DEBUG] Category: {category}, Score: {score:.2f}, Keywords: {keywords}")
                
                if score > best_score:
                    best_score = score
                    best_answer = qa.get('answer')
                    best_match_keywords = keywords
        
        print(f"[DEBUG] Best score: {best_score:.2f}, Best match keywords: {best_match_keywords}")
        
        # Return answer if matches found with improved threshold (raised from 0.15 to 0.35)
        if best_score >= 0.35:  # Increased threshold for stricter matching
            return best_answer
        else:
            return self._get_smart_response(user_message)
    
    def _respond_with_file_context(self, user_message: str, file_context: str) -> str:
        """Generate response about uploaded file"""
        print(f"[DEBUG] Responding with file context")
        print(f"[DEBUG] File context length: {len(file_context)}")
        
        user_lower = user_message.lower()
        
        # If it's just an image marker
        if "[User uploaded image:" in file_context:
            return "I've received your image! Unfortunately, I can only read documents and text files. However, I can still answer any questions about Matrix School. What would you like to know?"
        
        # If user asks about content
        if any(word in user_lower for word in ['what', 'summarize', 'tell', 'contains', 'says', 'content']):
            # Return first part of document
            preview = file_context[:500] + ("..." if len(file_context) > 500 else "")
            return f"Document preview:\n\n{preview}\n\nI can see your document. What specific information would you like to know from it?"
        
        # Try to match against file content
        context_lower = file_context.lower()
        user_words = set(user_lower.split())
        
        # Look for matches in file content
        matching_lines = []
        for line in file_context.split('\n'):
            line_lower = line.lower()
            if any(word in line_lower for word in user_words if len(word) > 3):
                matching_lines.append(line.strip())
        
        if matching_lines:
            response = "Based on your document:\n\n"
            response += "\n".join(matching_lines[:3])  # Return first 3 matching lines
            return response
        
        return f"I couldn't find that specific information in your document. Your document contains: {file_context[:200]}...\n\nCould you ask more specifically about what you're looking for?"
    
    def _get_smart_response(self, user_message: str) -> str:
        """Generate an intelligent response when no exact match is found"""
        user_lower = user_message.lower()
        
        # Try to extract key topic from user message
        topics = ['admission', 'academic', 'course', 'fee', 'scholarship', 'exam', 'grade', 'sport', 'hostel', 'library', 'tutor', 'counsel', 'career', 'contact', 'event', 'club']
        
        found_topics = [t for t in topics if t in user_lower]
        
        # Simple questions or unclear input
        if len(user_message) < 5:
            return "That's a bit short! 😊 Could you please ask a more detailed question? For example: 'How do I apply to Matrix?', 'What are the fees?', 'What sports are available?'"
        
        if found_topics:
            return f"I found some information about {found_topics[0]}, but your question is unclear. Could you be more specific? For example: 'How much is the admission fee?' or 'When are exams scheduled?'"
        
        return f"I'm not sure about your question regarding '{user_message[:40]}...'. " \
               "Try asking about: admission, academics, campus facilities, student support, events, or contact information at Matrix School."
    
    def _get_clarification_response(self, user_message: str) -> str:
        """Generate a helpful response when no exact match is found"""
        # Simple questions or unclear input
        if len(user_message) < 5:
            return "That's a bit short! 😊 Could you please ask a more detailed question? For example: 'How do I apply to Matrix?', 'What are the fees?', 'What sports are available?'"
        
        return f"I didn't quite understand your question about '{user_message[:40]}...'. " \
               "Try asking about: admission, academics, campus facilities, student support, events, or contact information at Matrix School."
    
    def get_suggestions(self) -> List[str]:
        """Get suggested questions for the user"""
        suggestions = []
        for category, questions in self.qa_database.items():
            if questions:
                suggestions.append(questions[0]['question'])
        return suggestions[:6]  # Return first 6 suggestions
    
    def get_categories(self) -> List[str]:
        """Get list of question categories"""
        return list(self.qa_database.keys())
