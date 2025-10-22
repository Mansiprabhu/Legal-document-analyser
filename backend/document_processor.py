# backend/document_processor.py
from typing import List
import re

def extract_text_from_file(file_bytes: bytes) -> str:
    """Extract text content from uploaded file bytes."""
    try:
        text = file_bytes.decode("utf-8", errors="ignore")
        # Clean excessive whitespace
        text = re.sub(r"\s+", " ", text).strip()
        return text
    except Exception as e:
        return f"Error reading file: {str(e)}"


# --- ENHANCED SUMMARIZER ---
def summarize_text(text: str) -> str:
    """
    Smart text summarizer (rule-based, lightweight).
    Extracts key legal info: parties, date, obligations, and key clauses.
    """
    if not text:
        return "No content found in document."

    # Key sentence extraction
    sentences = re.split(r'(?<=[.!?]) +', text)
    if len(sentences) <= 4:
        return text

    # Keywords that often indicate important legal sentences
    importance_keywords = [
        "agreement", "party", "parties", "shall", "responsible", "obligation",
        "payment", "term", "termination", "liability", "confidential", "dispute"
    ]

    key_sentences = []
    for s in sentences:
        if any(k in s.lower() for k in importance_keywords):
            key_sentences.append(s.strip())
        if len(key_sentences) >= 5:
            break

    summary = " ".join(key_sentences)
    if not summary:
        summary = " ".join(sentences[:5])  # fallback

    return summary.strip()


# --- EXPANDED RISK CLAUSE DETECTOR ---
def detect_risk_clauses(text: str) -> List[str]:
    """Detect high-risk legal clauses using keyword matching."""
    if not text:
        return []

    clause_groups = {
        "Termination": ["termination", "cancel", "breach", "expire", "default"],
        "Liability": ["liability", "damages", "indemnify", "loss", "negligence"],
        "Confidentiality": ["confidential", "non-disclosure", "nda", "privacy"],
        "Payment & Penalty": ["penalty", "late fee", "fine", "payment terms", "interest"],
        "Warranty": ["warranty", "guarantee", "defect", "assurance"],
        "Dispute Resolution": ["arbitration", "dispute", "jurisdiction", "governing law", "court"],
        "Intellectual Property": ["intellectual property", "copyright", "license", "ownership"],
        "Data Protection": ["gdpr", "data protection", "personal data", "security breach"],
        "Force Majeure": ["force majeure", "act of god", "natural disaster", "unforeseen circumstances"],
        "Non-Compete": ["non-compete", "solicit", "restriction", "competition"]
    }

    risks_found = []
    lower_text = text.lower()
    for clause_name, keywords in clause_groups.items():
        if any(k in lower_text for k in keywords):
            risks_found.append(clause_name)

    return risks_found
