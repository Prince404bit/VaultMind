from backend.retrieval.retriever import retrieve, RetrievedChunk
from backend.retrieval.context_builder import build_context
from backend.retrieval.prompt_builder import build_prompt
from typing import Tuple, List


def run_query_pipeline(question: str) -> Tuple[str, List[RetrievedChunk]]:
    chunks  = retrieve(question)
    context = build_context(chunks)
    prompt  = build_prompt(question, context)
    return prompt, chunks
