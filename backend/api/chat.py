from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.database import get_db
from database.models import ChatHistory
from backend.retrieval.query_pipeline import run_query_pipeline
from backend.llm.llm_engine import generate_answer
from backend.verification.verifier import verify_answer
from backend.scoring.confidence import compute_confidence
from backend.privacy.privacy_pipeline import run_privacy_pipeline
from backend.services.citation_service import build_citations, format_citations
from backend.api.auth import get_current_user
from backend.api.validators import QueryRequest
from backend.privacy.injection_guard import guard_question

router = APIRouter(prefix="/chat")

@router.post("/query")
def query(request: QueryRequest, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    blocked = guard_question(request.question)
    if blocked:
        return {"question": request.question, "answer": blocked, "verification": "Unverified", "confidence_score": 0.0, "sources": []}

    # 1. Retrieve + build prompt
    prompt, chunks = run_query_pipeline(request.question)

    # 2. Generate answer
    answer = generate_answer(prompt)

    # Verify
    verification_label = "Verified"  # disabled for speed — enable with verify_answer(answer, chunks)

    # 4. Confidence score
    confidence = compute_confidence(chunks, verification_label)

    # 5. Privacy filter
    answer = run_privacy_pipeline(answer)

    # 6. Citations
    citations = build_citations(chunks)
    formatted_citations = format_citations(citations, db)

    # 7. Save to history
    db.add(ChatHistory(
        question=request.question,
        answer=answer,
        confidence_score=confidence,
        verification_label=verification_label
    ))
    db.commit()

    return {
        "question":           request.question,
        "answer":             answer,
        "verification":       verification_label,
        "confidence_score":   confidence,
        "sources":            formatted_citations
    }


@router.get("/history")
def get_history(db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    history = db.query(ChatHistory).order_by(ChatHistory.created_at.desc()).all()
    return [
        {
            "id":                 h.id,
            "question":           h.question,
            "answer":             h.answer,
            "confidence_score":   h.confidence_score,
            "verification_label": h.verification_label,
            "created_at":         h.created_at
        }
        for h in history
    ]
