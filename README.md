# agentic-rag

Simple Agentic RAG demo with a FastAPI backend and Supabase vector database.

## Project structure

- backend/  
  - main.py — FastAPI app (routes: POST /upload, GET /chat)  
  - controllers/ — request handlers  
  - services/ — file parsing, chunking, embeddings, vector storage  
  - db/ — supabase client (reads SUPABASE_URL and SUPABASE_SERVICE_KEY from env)  
  - requirements.txt — Python dependencies for the backend

- frontend/  
  - index.html, script.js, style.css — minimal static UI

## Requirements

- Python 3.9+  
- Supabase project with:
  - a storage bucket named `documents`
  - a vector table/endpoint matching the code (`documents` table, `match_documents` query)
- Set environment variables (used by backend):
  - SUPABASE_URL
  - SUPABASE_SERVICE_KEY
  - GOOGLE_API_KEY (for the Gemini API)

Create a .env file (in backend/ or project root) with:
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_SERVICE_KEY=your-service-key
GOOGLE_API_KEY=your-api-key
```

Install dependencies (from project root):
```
python -m venv .venv
source venv/bin/activate
pip install -r backend/requirements.txt
```

## Running

1. Start the backend (from project root):
```
uvicorn backend.main:app --reload
```

2. Start the frontend (simple static server):
```
cd frontend
python -m http.server 5500
# open http://localhost:5500 in your browser
```

## API (basic)

- POST /upload
  - multipart/form-data file field (`file`)
  - The backend uploads the file to Supabase storage, extracts text (PDF via PyMuPDF), chunks it, and stores embeddings in Supabase Vector Store.

Example curl:
```
curl -F "file=@/path/to/doc.pdf" http://localhost:8000/upload
```

- GET /chat?query=your+question
  - Returns a chat/answer response (implementation in backend/controllers/chat_controller.py).

Example:
```
curl "http://localhost:8000/chat?query=What+is+this+document+about"
```

## Notes

- CORS is enabled for all origins in the backend for development.
- Ensure Supabase credentials have the required permissions (storage + database/vector functions).
- Adjust chunk sizes and embedding model configuration in `backend/services` and `backend/ai` as needed.

---

### Author
Felipe Rocha Verol