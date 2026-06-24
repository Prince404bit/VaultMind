from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from database.database import get_db
from backend.retrieval.query_pipeline import run_query_pipeline
from backend.llm.llm_engine import stream_answer
from backend.api.auth import get_current_user
from backend.api.validators import QueryRequest
from backend.privacy.injection_guard import guard_question

router = APIRouter(prefix="/stream")


@router.post("/query")
def stream_query(request: QueryRequest, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    blocked = guard_question(request.question)
    if blocked:
        def blocked_gen():
            yield f"data: {blocked}\n\n"
            yield "data: [DONE]\n\n"
        return StreamingResponse(blocked_gen(), media_type="text/event-stream")

    prompt, _ = run_query_pipeline(request.question)

    def generator():
        for token in stream_answer(prompt):
            yield f"data: {token}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(generator(), media_type="text/event-stream")
