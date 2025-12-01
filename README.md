# Flask Chatbot AI Project

Chatbot API dengan integrasi multiple LLM providers (OpenAI, Groq, Ollama) dan web interface.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Setup Environment Variables

Copy `.env.example` ke `.env` dan isi dengan API keys:

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

Edit `.env`:
```env
OPENAI_API_KEY=your_openai_key_here
GROQ_API_KEY=your_groq_key_here
LLM_PROVIDER=openai  # Options: openai, groq, ollama
```

### 3. Run Application

```bash
python app.py
```

### 4. Access Web Interface

Buka browser: `http://localhost:5000`

## 📁 Project Structure

```
chatbot-ai-project/
├── app.py                 # Flask application & routes
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables (not in git)
├── .env.example           # Environment template
├── models/
│   └── llm_model.py       # LLM integration (OpenAI, Groq, Ollama)
├── services/
│   └── chatbot_service.py # Chatbot business logic
├── templates/
│   └── index.html         # Web interface
└── utils/
    └── __init__.py
```

## 🔧 Configuration

### LLM Provider Selection

Ubah `LLM_PROVIDER` di file `.env`:

- `LLM_PROVIDER=openai` → Menggunakan OpenAI GPT-4o-mini
- `LLM_PROVIDER=groq` → Menggunakan Groq llama-3.1-8b-instant
- `LLM_PROVIDER=ollama` → Menggunakan Ollama local (llama3)

### Models Used

| Provider | Model | Description |
|----------|-------|-------------|
| OpenAI | `gpt-4o-mini` | Cost-effective, high quality |
| Groq | `llama-3.1-8b-instant` | Fast inference with LPU |
| Ollama | `llama3` | Local, privacy-focused |

## 📡 API Endpoints

### POST `/chat`

Send message to chatbot:

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Halo"}'
```

Response:
```json
{
  "reply": "Halo! Ada yang bisa saya bantu?\n\n..."
}
```

### GET `/health`

Health check endpoint:

```bash
curl http://localhost:5000/health
```

## 🎯 Features

- ✅ Multiple LLM providers (OpenAI, Groq, Ollama)
- ✅ Web interface dengan UI modern
- ✅ Greeting detection
- ✅ Environment-based configuration
- ✅ Error handling & validation
- ✅ CORS enabled

## 📚 Documentation

Untuk dokumentasi teknis lengkap, lihat [DOCUMENTATION.md](./DOCUMENTATION.md)

## 🔐 Security Notes

- Jangan commit file `.env` ke Git
- Simpan API keys dengan aman
- Gunakan environment variables untuk production

## 📝 License

This project is for educational purposes.

