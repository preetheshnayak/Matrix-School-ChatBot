# 🎓 Matrix School Chatbot

A comprehensive, AI-powered chatbot designed to answer questions from students and parents about admission, academics, campus life, and more. With an extensive Q&A database covering 100+ topics, it provides intelligent responses to both simple and complex questions.

## Features

✨ **Comprehensive Q&A System**
- Answers 76+ questions covering admission, academics, campus, facilities, management, support, and general topics
- Intelligent keyword-based matching for accurate responses
- Categorized knowledge base with 7 major categories (Admission, Academics, Campus, Facilities, Management, Support, General)
- Handles both basic student questions and detailed parent inquiries
- Easy to expand with custom questions

🎨 **Modern User Interface**
- Clean, responsive design with Matrix branding
- Dark sidebar with category navigation
- Real-time chat interface with smooth animations
- Suggested questions for easy exploration
- Mobile-friendly responsive layout
- Professional gradient design

🚀 **Easy to Deploy**
- Python Flask backend
- No database required (uses JSON for Q&A data)
- CORS enabled for easy integration
- Zero external API dependencies

## Project Structure

```
Chatbot/
├── app.py                  # Flask backend server
├── chatbot.py             # Chatbot logic & Q&A engine
├── index.html             # Main chat interface
├── requirements.txt       # Python dependencies
├── css/
│   └── style.css         # Chatbot styling (1000+ lines)
├── js/
│   └── script.js         # Frontend JavaScript
├── data/
│   └── qa_database.json  # Comprehensive Q&A knowledge base (76+ questions, 7 categories)
├── test_chatbot.py      # Test suite for chatbot functionality
├── test_facilities_management.py  # Test suite for new facility/management features
└── README.md
```

## Q&A Coverage

Matrix Chatbot covers questions in these categories:

### 👨‍🎓 **Admission** (10 Q&As)
- How to apply, admission fees, scholarships
- Entrance exams, required documents
- Transfer policies, special needs support
- International and NRI student admission

### 📚 **Academics** (13 Q&As)
- Courses and curriculum, grading system
- Attendance and exam schedules
- Assignment policies, semester duration
- Board exam preparation, competitive exam coaching
- Remedial and advanced learner programs
- Online learning, co-curricular activities
- Field trips and science projects

### 🏫 **Campus Facilities** (9 Q&As)
- Library, sports facilities, dining
- Hostel accommodation, transportation  
- Laboratory infrastructure
- Classroom facilities, auditorium
- Green spaces and sustainability

### 🏢 **Facilities & Infrastructure** (15 Q&As)
- Building infrastructure and campus size
- Technology infrastructure and network
- Safety and security systems
- Power backup and generators
- Water and sanitation systems
- Waste management and composting
- Parking facilities
- Campus maintenance procedures
- Laboratory equipment and resources
- Classroom setup and furniture
- Hostel amenities and room types
- Energy conservation and renewable sources
- Accessibility for disabled students
- Furniture quality standards
- Space allocation and capacity planning

### 👔 **Management & Administration** (10 Q&As)
- Principal and vice principals information
- Department heads and faculty directory
- Staff qualifications and profiles
- Counselors and support staff
- Organizational structure and hierarchy
- Administrative offices and locations
- School policies and procedures
- Decision-making processes
- Vision and mission statement
- Complete contact information

### 🤝 **Student Support** (9 Q&As)
- Tutoring services, counseling
- Disability accommodations, financial aid
- Medical clinic, career counseling
- Parent communication, student recognition
- Discipline and grievance procedures

### ℹ️ **General Information** (10 Q&As)
- Contact information, academic calendar
- Events and activities, clubs
- Career opportunities and internships
- Alumni network, certifications
- Parent involvement, uniform policy
- Safety and anti-bullying measures

## Quick Start Guide

### 1. **Install Dependencies**

```bash
# Navigate to the Chatbot folder
cd "C:\Users\poorn\Desktop\Chatbot"

# Install Python dependencies
pip install -r requirements.txt
```

### 2. **Run the Backend Server**

```bash
# Start Flask server
python app.py
```

You should see:
```
 * Running on http://localhost:5000/
```

### 3. **Open the Chatbot**

Open your web browser and go to:
```
file:///C:/Users/poorn/Desktop/Chatbot/index.html
```

Or use a local web server:
```bash
# Option 1: Python 3
python -m http.server 8000

# Option 2: Node.js  
npx http-server

# Then visit: http://localhost:8000
```

## How to Use

1. **Type a Question**: Enter any question in the input field
2. **Use Categories**: Click category buttons to filter question types
3. **Try Suggestions**: Click suggested questions to see instant answers
4. **Clear Chat**: Click "Clear Chat" to start a new conversation
5. **Press Enter**: Send your message quickly with Enter key

## Example Questions

**Admission:**
- "How do I apply for admission to Matrix?"
- "Are scholarships available?"
- "What is the admission fee?"
- "Can international students apply?"

**Facilities & Infrastructure:**
- "What is the building infrastructure like?"
- "Does the school have parking facilities?"
- "What is the technology infrastructure?"
- "Are there safety and security measures?"
- "What about power backup?"
- "How is waste managed?"
- "Is the campus accessible for disabled students?"

**Management & Administration:**
- "Who is the principal of Matrix?"
- "What is the organizational structure?"
- "Where are the administrative offices?"
- "What are the school policies?"
- "Tell me about the school's vision and mission?"
- "What are the qualifications of teachers?"

**Academics:**
- "What courses are available at Matrix?"
- "How are grades calculated?"
- "When are exams scheduled?"
- "Does Matrix prepare for JEE/NEET?"

**Campus Life:**
- "What sports facilities are available?"
- "What's the library hours?"
- "Is on-campus housing available?"
- "How do I get to campus?"

**Support:**
- "Is tutoring available?"
- "Are counseling services available?"
- "What accommodations for disabilities?"

## Customization

### Add More Questions

Edit `data/qa_database.json` to add custom questions:

```json
{
    "category_name": [
        {
            "keywords": ["keyword1", "keyword2", "keyword3"],
            "question": "What is your question?",
            "answer": "Your detailed answer here with all relevant information."
        }
    ]
}
```

### Change School Name

Replace all instances of "Matrix" with your school name in:
- `data/qa_database.json` (Q&A answers)
- `index.html` (page title and header)
- `js/script.js` (welcome messages)
- `chatbot.py` (default responses)

### Change Colors/Styling

Modify `css/style.css`:
- Primary gradient: Lines 38-39 (#667eea to #764ba2)
- Button colors: Change #667eea hex code (appears multiple times)
- Background colors: Search for all hex colors to customize theme

### Deploy Online

1. **Backend**: Deploy to Heroku, AWS, Railway, or similar
2. **Frontend**: Host on GitHub Pages, Netlify, or Vercel
3. **Update API_URL** in `js/script.js`:
   ```javascript
   const API_URL = 'https://your-deployed-backend.com/api';
   ```

## System Requirements

- **Python 3.8+**
- **Modern Web Browser** (Chrome, Firefox, Safari, Edge)
- **Windows/Mac/Linux**
- **Internet connection** (for backend server)

## API Endpoints

The Flask backend provides these REST endpoints:

- `GET /api/health` - Health check
- `GET /api/categories` - Get question categories
- `GET /api/suggestions` - Get suggested questions
- `POST /api/chat` - Send message and get response

## Troubleshooting

### "Connection refused" error?
- Make sure Flask server is running on port 5000
- Check if port 5000 is available: `netstat -ano | findstr :5000`
- Restart the Flask server

### Chatbot not responding to some questions?
- Add the question to `qa_database.json`
- Make sure keywords are relevant and lowercase
- Check browser console (F12) for JavaScript errors

### Server starts but shows 404 errors?
- This is normal! Flask doesn't serve the HTML file. Use file:/// or a local server
- The 404 is just for the root path `/`. API endpoints are working fine.

### Port 5000 already in use?
- Kill the process: `netstat -ano | findstr :5000` then `taskkill /PID <PID> /F`
- Or change port in `app.py`: `app.run(port=5001)`

## Testing the Chatbot

Test these questions to verify it's working:

```
1. "How do I apply?"
2. "What scholarships are available?"
3. "Tell me about sports facilities"
4. "Is tutoring available?"
5. "How can I contact the school?"
```

## Future Enhancements

🔮 Potential upgrades:
- Integration with ChatGPT API for more natural NLP responses
- Database integration for persistent conversation history
- Multi-language support (Hindi, Spanish, etc.)
- Voice input/output (speech-to-text, text-to-speech)
- Admin dashboard for updating Q&A without code
- Integration with school LMS (Learning Management System)
- Analytics and user feedback system
- Mobile app version
- Chatbot learning from conversations

## Technical Details

**Backend:**
- Framework: Flask 2.3.3
- Language: Python 3.8+  
- Architecture: REST API with JSON-based chatbot
- CORS Enabled: Yes, for cross-domain requests
- Advanced NLP: Synonym matching, fuzzy matching, intelligent question cleaning

**Frontend:**
- HTML5, CSS3, Vanilla JavaScript (No frameworks!)
- Responsive design (works on mobile, tablet, desktop)
- Smooth animations and transitions
- Real-time chat UI updates
- Dynamic category navigation

**Q&A Engine:**
- Advanced keyword-based matching system with 4-tier similarity detection
- Category-based organization (7 categories)
- 76+ pre-built questions and answers
- Extensible JSON-based knowledge base
- Synonym dictionary support (12+ synonym groups)
- Fuzzy matching for handling typos and variations
- Intelligent question cleaning and processing
- Greeting pattern recognition (20+ variations)
- Intelligent clarification responses

## License

Free to use and modify for educational purposes. Customize with your school information.

## Support

For questions about setup or customization, refer to the troubleshooting section above.

---

**Built by** an AI Assistant  
**For** Schools and Colleges  
**Version** 3.0 - Complete facility and management information system!  

**Latest Updates:**
- ✅ Added 15 comprehensive facility & infrastructure questions
- ✅ Added 10 management & administration questions
- ✅ Advanced NLP with synonym matching and fuzzy matching
- ✅ Improved greeting and typo recognition
- ✅ Total: 76+ Q&As across 7 categories

**Enjoy your chatbot!** 🎓💬

#   M a t r i x - S c h o o l - C h a t B o t  
 