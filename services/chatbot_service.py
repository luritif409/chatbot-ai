"""
Chatbot Service
Handles message processing with greeting detection
"""
from models.llm_model import generate_reply


def process_message(message: str) -> str:
    """
    Process user message with greeting detection and LLM response.
    
    Args:
        message: User input message
        
    Returns:
        Combined reply with greeting (if detected) and LLM response
    """
    # Normalize message for greeting detection
    message_lower = message.lower().strip()
    
    # Greeting keywords (case insensitive)
    greetings = ["hi", "halo", "hey", "hello", "hai", "hallo"]
    
    # Check if message contains greeting
    has_greeting = any(greeting in message_lower for greeting in greetings)
    
    # Standard greeting response
    greeting_reply = ""
    if has_greeting:
        greeting_reply = "Halo! Ada yang bisa saya bantu?\n\n"
    
    # Generate LLM reply
    try:
        llm_reply = generate_reply(message)
    except Exception as e:
        llm_reply = f"Maaf, terjadi kesalahan saat memproses pesan: {str(e)}"
    
    # Combine greeting and LLM reply
    if greeting_reply:
        return greeting_reply + llm_reply
    else:
        return llm_reply

