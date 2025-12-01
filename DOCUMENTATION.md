# Dokumentasi Teknis - Flask Chatbot API dengan LLM Integration

## 📋 Daftar Isi

1. [Overview](#overview)
2. [Arsitektur Sistem](#arsitektur-sistem)
3. [Model Selection & Reasoning](#model-selection--reasoning)
4. [Flow Diagram](#flow-diagram)
5. [Komponen Utama](#komponen-utama)
6. [Environment Configuration](#environment-configuration)
7. [API Endpoints](#api-endpoints)
8. [Error Handling](#error-handling)

---

## Overview

Proyek ini adalah **Flask-based Chatbot API** yang mengintegrasikan berbagai Large Language Model (LLM) provider untuk menghasilkan respons yang cerdas. Sistem dirancang dengan arsitektur modular yang memungkinkan perpindahan antar provider LLM dengan mudah melalui konfigurasi environment variable.

### Teknologi Stack
- **Backend**: Flask (Python)
- **LLM Providers**: OpenAI, Groq, Ollama
- **Frontend**: HTML/CSS/JavaScript (Web Interface)
- **Configuration**: python-dotenv

---

## Arsitektur Sistem

```
┌─────────────────────────────────────────────────────────────┐
│                      Client (Browser)                        │
└──────────────────────────┬──────────────────────────────────┘
                           │ HTTP Request
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    Flask Application (app.py)                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Route: /   │  │ Route: /chat │  │ Route: /health│      │
│  │  (Web UI)    │  │   (API)      │  │  (Health)     │      │
│  └──────────────┘  └──────┬───────┘  └──────────────┘      │
│                            │                                 │
└────────────────────────────┼─────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│              Chatbot Service (chatbot_service.py)           │
│  ┌────────────────────────────────────────────────────┐   │
│  │  1. Greeting Detection                               │   │
│  │  2. Message Processing                               │   │
│  │  3. Call LLM Model                                   │   │
│  └───────────────────────┬──────────────────────────────┘   │
└──────────────────────────┼──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│              LLM Model Layer (llm_model.py)                 │
│  ┌────────────────────────────────────────────────────┐   │
│  │  Model Selection Based on LLM_PROVIDER:           │   │
│  │  • openai → OpenAI API (gpt-4o-mini)              │   │
│  │  • groq   → Groq API (llama-3.1-8b-instant)       │   │
│  │  • ollama → Ollama Local (llama3)                 │   │
│  └───────────────────────┬──────────────────────────────┘   │
└──────────────────────────┼──────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                   │
        ▼                  ▼                   ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   OpenAI     │  │     Groq     │  │    Ollama    │
│   API        │  │     API      │  │   (Local)    │
└──────────────┘  └──────────────┘  └──────────────┘
```

---

## Model Selection & Reasoning

### 1. **Pemilihan Model Berdasarkan Environment Variable**

Sistem menggunakan **Strategy Pattern** untuk memilih provider LLM secara dinamis berdasarkan environment variable `LLM_PROVIDER`.

#### Alasan Desain:
- **Flexibility**: Memungkinkan perpindahan provider tanpa mengubah kode
- **Maintainability**: Setiap provider diisolasi dalam fungsi terpisah
- **Testability**: Mudah di-test dengan mock provider
- **Cost Management**: User dapat memilih provider sesuai budget

#### Implementasi:

```python
# models/llm_model.py
def generate_reply(message: str) -> str:
    provider = os.getenv("LLM_PROVIDER", "openai").lower()
    
    if provider == "openai":
        return _generate_openai_reply(message)
    elif provider == "groq":
        return _generate_groq_reply(message)
    elif provider == "ollama":
        return _generate_ollama_reply(message)
```

**Reasoning:**
- Default ke `openai` jika tidak diset (backward compatibility)
- Case-insensitive untuk menghindari error typo
- Setiap provider memiliki implementasi terpisah untuk isolasi error

---

### 2. **Model Selection per Provider**

#### **OpenAI - GPT-4o-mini**

```python
model="gpt-4o-mini"
```

**Reasoning:**
- **Cost-effective**: Lebih murah dari GPT-4 tapi tetap powerful
- **Fast response**: Optimized untuk latency rendah
- **Good quality**: Kualitas respons yang baik untuk chatbot
- **Widely available**: API stabil dan reliable

#### **Groq - llama-3.1-8b-instant**

```python
model="llama-3.1-8b-instant"
```

**Reasoning:**
- **Speed**: Groq menggunakan LPU (Language Processing Unit) untuk inferensi sangat cepat
- **Open-source model**: Berbasis Llama 3.1 yang open-source
- **Cost-effective**: Pricing yang kompetitif
- **Latest stable**: Model terbaru yang tidak decommissioned
- **8B parameters**: Balance antara kualitas dan kecepatan

**Migration Note:**
- Model lama `llama3-8b-8192` sudah decommissioned
- Diganti dengan `llama-3.1-8b-instant` yang merupakan versi terbaru

#### **Ollama - llama3 (Local)**

```python
model = os.getenv("OLLAMA_MODEL", "llama3")
```

**Reasoning:**
- **Privacy**: Data tidak dikirim ke cloud (on-premise)
- **No cost**: Tidak ada biaya API
- **Offline**: Bisa berjalan tanpa internet
- **Customizable**: User bisa install model apapun
- **Default llama3**: Model yang populer dan stabil

---

### 3. **Parameter Configuration**

Semua provider menggunakan parameter yang konsisten:

```python
temperature=0.7,
max_tokens=500
```

**Reasoning:**

- **temperature=0.7**:
  - Balance antara kreativitas dan konsistensi
  - 0.0 = sangat deterministik (sama setiap kali)
  - 1.0 = sangat kreatif (variasi tinggi)
  - 0.7 = sweet spot untuk chatbot conversation

- **max_tokens=500**:
  - Cukup untuk respons yang informatif
  - Tidak terlalu panjang (menghemat cost)
  - Optimal untuk chat interface

---

## Flow Diagram

### Request Flow (End-to-End)

```
1. User Input (Web UI)
   │
   ├─► POST /chat
   │   │
   │   ├─► Validate JSON
   │   │   └─► Check: message field exists
   │   │
   │   ├─► chatbot_service.process_message()
   │   │   │
   │   │   ├─► Greeting Detection
   │   │   │   └─► Keywords: ["hi", "halo", "hey", "hello", "hai", "hallo"]
   │   │   │
   │   │   └─► llm_model.generate_reply()
   │   │       │
   │   │       ├─► Read LLM_PROVIDER from .env
   │   │       │
   │   │       ├─► Route to Provider:
   │   │       │   │
   │   │       │   ├─► OpenAI:
   │   │       │   │   ├─► Check OPENAI_API_KEY
   │   │       │   │   ├─► Create OpenAI client
   │   │       │   │   └─► Call chat.completions.create()
   │   │       │   │
   │   │       │   ├─► Groq:
   │   │       │   │   ├─► Check GROQ_API_KEY
   │   │       │   │   ├─► Create Groq client
   │   │       │   │   └─► Call chat.completions.create()
   │   │       │   │
   │   │       │   └─► Ollama:
   │   │       │       ├─► Check OLLAMA_URL (default: localhost:11434)
   │   │       │       ├─► Check OLLAMA_MODEL (default: llama3)
   │   │       │       └─► POST to /api/generate
   │   │       │
   │   │       └─► Return generated reply
   │   │
   │   └─► Combine greeting + LLM reply
   │
   └─► JSON Response: {"reply": "..."}
```

### Model Selection Flow

```
Environment Variable: LLM_PROVIDER
│
├─► "openai" (default)
│   └─► _generate_openai_reply()
│       ├─► Validate: OPENAI_API_KEY exists
│       ├─► Client: OpenAI(api_key=...)
│       └─► Model: "gpt-4o-mini"
│
├─► "groq"
│   └─► _generate_groq_reply()
│       ├─► Validate: GROQ_API_KEY exists
│       ├─► Client: Groq(api_key=...)
│       └─► Model: "llama-3.1-8b-instant"
│
└─► "ollama"
    └─► _generate_ollama_reply()
        ├─► URL: OLLAMA_URL or "http://localhost:11434"
        ├─► Model: OLLAMA_MODEL or "llama3"
        └─► Request: POST /api/generate
```

---

## Komponen Utama

### 1. **app.py** - Flask Application

**Fungsi:**
- Entry point aplikasi
- Route handling
- Request validation
- Error handling

**Key Features:**
- CORS enabled untuk web interface
- JSON validation
- Health check endpoint

### 2. **services/chatbot_service.py** - Business Logic

**Fungsi:**
- Greeting detection
- Message preprocessing
- Orchestrating LLM calls

**Reasoning:**
- **Separation of Concerns**: Business logic terpisah dari API layer
- **Reusability**: Bisa digunakan dari berbagai entry point
- **Testability**: Mudah di-test tanpa Flask context

### 3. **models/llm_model.py** - LLM Integration Layer

**Fungsi:**
- Provider abstraction
- Model selection
- API calls ke berbagai provider

**Reasoning:**
- **Abstraction**: Client code tidak perlu tahu detail provider
- **Extensibility**: Mudah menambah provider baru
- **Error Isolation**: Error dari satu provider tidak mempengaruhi yang lain

---

## Environment Configuration

### File: `.env`

```env
OPENAI_API_KEY=sk-proj-...
GROQ_API_KEY=gsk_...
LLM_PROVIDER=openai
```

### Variable Descriptions:

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `LLM_PROVIDER` | No | `openai` | Provider yang digunakan: `openai`, `groq`, `ollama` |
| `OPENAI_API_KEY` | Yes (if OpenAI) | - | API key dari OpenAI platform |
| `GROQ_API_KEY` | Yes (if Groq) | - | API key dari Groq console |
| `OLLAMA_URL` | No | `http://localhost:11434` | URL Ollama server (untuk local) |
| `OLLAMA_MODEL` | No | `llama3` | Model Ollama yang digunakan |

### Configuration Logic:

```python
# Priority: Environment Variable > Default Value
provider = os.getenv("LLM_PROVIDER", "openai")  # Default: openai
ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434")  # Default: localhost
```

**Reasoning:**
- Default values memastikan aplikasi bisa jalan tanpa konfigurasi minimal
- Environment variables memungkinkan konfigurasi per environment (dev, prod)
- Tidak hardcode untuk fleksibilitas

---

## API Endpoints

### 1. `GET /` - Web Interface

**Response:** HTML page dengan chat interface

**Purpose:** User-friendly web UI untuk berinteraksi dengan chatbot

### 2. `POST /chat` - Chat API

**Request:**
```json
{
  "message": "Halo, bagaimana kabarnya?"
}
```

**Response (Success):**
```json
{
  "reply": "Halo! Ada yang bisa saya bantu?\n\nSaya baik-baik saja, terima kasih! Ada yang bisa saya bantu hari ini?"
}
```

**Response (Error):**
```json
{
  "error": "Missing 'message' field in request"
}
```

**Status Codes:**
- `200`: Success
- `400`: Bad Request (validation error)
- `500`: Internal Server Error

### 3. `GET /health` - Health Check

**Response:**
```json
{
  "status": "healthy",
  "service": "chatbot-api"
}
```

**Purpose:** Monitoring dan health check untuk deployment

---

## Error Handling

### Error Handling Strategy

#### 1. **API Key Validation**

```python
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables")
```

**Reasoning:**
- Fail fast: Error langsung terdeteksi saat startup
- Clear error message: User tahu apa yang kurang
- Prevent runtime errors: Tidak crash di tengah request

#### 2. **Provider Error Isolation**

```python
try:
    llm_reply = generate_reply(message)
except Exception as e:
    llm_reply = f"Maaf, terjadi kesalahan saat memproses pesan: {str(e)}"
```

**Reasoning:**
- Graceful degradation: Aplikasi tetap berjalan meski LLM error
- User-friendly: Error message dalam bahasa Indonesia
- Logging opportunity: Error bisa di-log untuk debugging

#### 3. **Request Validation**

```python
if not request.is_json:
    return jsonify({"error": "Content-Type must be application/json"}), 400

if "message" not in data:
    return jsonify({"error": "Missing 'message' field in request"}), 400
```

**Reasoning:**
- Input validation: Mencegah invalid requests
- Clear error messages: Client tahu apa yang salah
- HTTP status codes: Standard REST API practice

---

## Model Selection Reasoning Summary

### Mengapa Multi-Provider?

1. **Cost Optimization**
   - User bisa pilih provider sesuai budget
   - Groq lebih murah untuk high-volume
   - Ollama gratis untuk on-premise

2. **Reliability**
   - Fallback jika satu provider down
   - Redundancy untuk production

3. **Performance**
   - Groq: Speed (LPU)
   - OpenAI: Quality
   - Ollama: Privacy

4. **Flexibility**
   - Development: Ollama (no cost)
   - Production: OpenAI/Groq (quality/speed)

### Model Choice Reasoning

| Provider | Model | Use Case | Reasoning |
|----------|-------|----------|-----------|
| OpenAI | gpt-4o-mini | General purpose | Best quality, reliable, cost-effective |
| Groq | llama-3.1-8b-instant | High-speed needs | Fastest inference, good quality |
| Ollama | llama3 | Privacy/offline | No API cost, data privacy, offline capable |

---

## Best Practices Implemented

1. **Environment-based Configuration**: Tidak hardcode credentials
2. **Error Handling**: Graceful degradation dengan clear messages
3. **Modular Design**: Separation of concerns (API, Service, Model)
4. **Type Hints**: Python type hints untuk maintainability
5. **Documentation**: Docstrings untuk semua fungsi
6. **CORS**: Enabled untuk web interface
7. **Validation**: Input validation di API layer

---

## Kesimpulan

Sistem ini dirancang dengan prinsip **flexibility**, **maintainability**, dan **reliability**. Pemilihan model berdasarkan environment variable memungkinkan adaptasi cepat terhadap kebutuhan bisnis, sementara arsitektur modular memudahkan maintenance dan testing.

**Key Takeaways:**
- Model selection adalah **runtime decision** berdasarkan config
- Setiap provider diisolasi untuk **error containment**
- Default values memastikan **zero-config startup**
- Error handling memastikan **graceful degradation**

---

**Dokumen ini dibuat untuk:** Flask Chatbot AI Project  
**Versi:** 1.0  
**Terakhir diupdate:** 2025

