"""
LLM Model Integration
Supports OpenAI, Groq, and Ollama providers
"""
import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


def generate_reply(message: str) -> str:
    """
    Generate reply from LLM based on LLM_PROVIDER environment variable.
    
    Args:
        message: User message to process
        
    Returns:
        Generated reply from LLM
        
    Raises:
        ValueError: If LLM_PROVIDER is not set or invalid
        Exception: If API call fails
    """
    provider = os.getenv("LLM_PROVIDER", "openai").lower()
    
    if provider == "openai":
        return _generate_openai_reply(message)
    elif provider == "groq":
        return _generate_groq_reply(message)
    elif provider == "ollama":
        return _generate_ollama_reply(message)
    else:
        raise ValueError(f"Unsupported LLM_PROVIDER: {provider}. Supported: openai, groq, ollama")


def _generate_openai_reply(message: str) -> str:
    """Generate reply using OpenAI API"""
    try:
        from openai import OpenAI
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        client = OpenAI(api_key=api_key)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": message}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content.strip()
    
    except ImportError:
        raise ImportError("openai package not installed. Install with: pip install openai")
    except Exception as e:
        raise Exception(f"OpenAI API error: {str(e)}")


def _generate_groq_reply(message: str) -> str:
    """Generate reply using Groq API"""
    try:
        from groq import Groq
        
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        client = Groq(api_key=api_key)
        
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": message}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content.strip()
    
    except ImportError:
        raise ImportError("groq package not installed. Install with: pip install groq")
    except Exception as e:
        raise Exception(f"Groq API error: {str(e)}")


def _generate_ollama_reply(message: str) -> str:
    """Generate reply using Ollama (local LLM)"""
    try:
        import requests
        
        ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434")
        model = os.getenv("OLLAMA_MODEL", "llama3")
        
        response = requests.post(
            f"{ollama_url}/api/generate",
            json={
                "model": model,
                "prompt": message,
                "stream": False
            },
            timeout=30
        )
        
        if response.status_code != 200:
            raise Exception(f"Ollama API returned status {response.status_code}: {response.text}")
        
        result = response.json()
        return result.get("response", "").strip()
    
    except ImportError:
        raise ImportError("requests package not installed. Install with: pip install requests")
    except Exception as e:
        raise Exception(f"Ollama API error: {str(e)}")

