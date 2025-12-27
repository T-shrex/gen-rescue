# AI Emergency & Recommendation Backend

This is a minimal FastAPI backend for emergency response and recommendations using OpenAI APIs (LLM, embeddings, Whisper, vision). It's intended as a hackathon/portfolio-ready scaffold.

Quick start (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
setx OPENAI_API_KEY "your_api_key_here"
uvicorn main:app --reload
```

Endpoints:
- `POST /query` - text query
- `POST /audio` - audio upload -> transcript + response
- `POST /image` - image upload -> hazard detection
