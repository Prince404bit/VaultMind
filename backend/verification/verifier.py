from typing import List
from backend.retrieval.retriever import RetrievedChunk
from backend.llm.llm_engine import generate_answer
from backend.logger import get_logger

logger = get_logger(__name__)

VERIFICATION_PROMPT = """You are a fact-checker. Compare the ANSWER against the CONTEXT below.

CONTEXT:
{context}

ANSWER:
{answer}

Classify the answer as one of:
- Verified         (answer is fully supported by context)
- Partially Verified (answer is mostly supported but has minor gaps)
- Unverified       (answer is not supported by context)

Reply with ONLY one of those three labels."""


def verify_answer(answer: str, chunks: List[RetrievedChunk]) -> str:
    if not chunks:
        return "Unverified"

    context = "\n\n".join(c.text for c in chunks)
    prompt  = VERIFICATION_PROMPT.format(context=context, answer=answer)

    try:
        label = generate_answer(prompt).strip()
        if "Partially" in label:
            return "Partially Verified"
        elif "Verified" in label:
            return "Verified"
        else:
            return "Unverified"
    except Exception as e:
        logger.error(f"Verification failed: {e}")
        return "Unverified"
