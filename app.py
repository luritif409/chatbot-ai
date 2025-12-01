"""
Flask Chatbot API
Main application with /chat endpoint and web interface
"""
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from dotenv import load_dotenv
from services.chatbot_service import process_message
import os

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for all routes
CORS(app)


@app.route('/')
def index():
    """Serve web interface"""
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """
    Chat endpoint that processes user messages.
    
    Request JSON:
        {
            "message": "user message here"
        }
    
    Response JSON:
        {
            "reply": "bot reply here"
        }
    """
    try:
        # Validate request
        if not request.is_json:
            return jsonify({"error": "Content-Type must be application/json"}), 400
        
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "Request body is empty"}), 400
        
        if "message" not in data:
            return jsonify({"error": "Missing 'message' field in request"}), 400
        
        message = data.get("message", "").strip()
        
        if not message:
            return jsonify({"error": "Message cannot be empty"}), 400
        
        # Process message through chatbot service
        reply = process_message(message)
        
        return jsonify({"reply": reply}), 200
    
    except Exception as e:
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "chatbot-api"}), 200


if __name__ == '__main__':
    # Get port from environment or default to 5000
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    
    print(f"Starting Flask Chatbot API on port {port}")
    print(f"LLM Provider: {os.getenv('LLM_PROVIDER', 'openai')}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)

