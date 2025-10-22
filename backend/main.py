# backend/main.py
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from document_processor import extract_text_from_file, summarize_text, detect_risk_clauses

app = FastAPI(title="Legal Document Analyzer API")

# Enable CORS for your React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "✅ Legal Document Analyzer API is running!"}


@app.post("/analyze")
async def analyze_document(file: UploadFile = File(...)):
    """Analyze uploaded legal document."""
    content = await file.read()
    text = extract_text_from_file(content)
    summary = summarize_text(text)
    risks = detect_risk_clauses(text)

    # Basic transparency logic — fewer risks = higher score
    transparency_score = max(0, 100 - len(risks) * 8)
    transparency_score = min(transparency_score, 100)

    return {
        "summary": summary,
        "risk_clauses": risks,
        "transparency": f"{transparency_score}%"
    }
