SYSTEM_PROMPT = """You are a private AI assistant. Answer ONLY using the context provided below.
If the answer is not present in the context, respond exactly with:
"I could not find this information in the provided documents."
Never invent facts. Never use outside knowledge."""


def build_prompt(question: str, context: str) -> str:
    return f"""{SYSTEM_PROMPT}

--- CONTEXT START ---
{context}
--- CONTEXT END ---

Question: {question}
Answer:"""
