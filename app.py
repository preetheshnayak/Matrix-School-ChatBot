from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot import Chatbot
import json
import base64

app = Flask(__name__)
CORS(app)

# Initialize chatbot
chatbot = Chatbot()

# Store uploaded file content temporarily
uploaded_file_context = None

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages with optional file uploads"""
    global uploaded_file_context
    
    data = request.json
    user_message = data.get('message', '').strip()
    file_data = data.get('file', None)
    
    # Process file if provided
    if file_data:
        try:
            file_name = file_data.get('name', 'document')
            file_type = file_data.get('type', 'text')
            file_content = file_data.get('content', '')
            
            # Extract text from content
            if file_type.startswith('image/'):
                # For images, store the note that an image was uploaded
                uploaded_file_context = f"[User uploaded image: {file_name}]"
                print(f"Image uploaded: {file_name}")
            else:
                # For text files, store the content
                uploaded_file_context = file_content
                print(f"File uploaded: {file_name}, Content length: {len(file_content)}")
        except Exception as e:
            print(f"Error processing file: {e}")
            uploaded_file_context = None
    
    # If no message but file is provided, ask what to do with it
    if not user_message and file_data:
        return jsonify({
            'user_message': f'Document uploaded: {file_data.get("name", "Unknown")}',
            'bot_response': f'I\'ve received your file: {file_data.get("name")}. What would you like to know about it?'
        })
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    # Get response from chatbot (pass file context if available)
    response = chatbot.get_response(user_message, file_context=uploaded_file_context)
    
    return jsonify({
        'user_message': user_message,
        'bot_response': response
    })

@app.route('/api/suggestions', methods=['GET'])
def suggestions():
    """Get suggested questions"""
    suggestions_list = chatbot.get_suggestions()
    return jsonify({'suggestions': suggestions_list})

@app.route('/api/categories', methods=['GET'])
def categories():
    """Get question categories"""
    cats = chatbot.get_categories()
    return jsonify({'categories': cats})

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'OK'})

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
