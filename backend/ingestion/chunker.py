from dataclasses import dataclass
from typing import List

from backend.config import config
from backend.ingestion.extractor import ExtractedText
from backend.logger import get_logger

logger = get_logger(__name__)

CHUNK_SIZE    = config["chunking"]["chunk_size"]
CHUNK_OVERLAP = config["chunking"]["chunk_overlap"]


@dataclass
class Chunk:
    chunk_id:    str
    document_id: str
    page_number: int
    text:        str


def chunk_document(extracted: ExtractedText) -> List[Chunk]:
    chunks = []
    chunk_index = 0

    for page in extracted.pages:
        words = page.text.split()
        start = 0
        while start < len(words):
            end        = start + CHUNK_SIZE
            chunk_text = " ".join(words[start:end])
            if chunk_text.strip():
                chunk_id = f"{extracted.document_id}_p{page.page_number}_c{chunk_index}"
                chunks.append(Chunk(
                    chunk_id=chunk_id,
                    document_id=extracted.document_id,
                    page_number=page.page_number,
                    text=chunk_text
                ))
                chunk_index += 1
            start += CHUNK_SIZE - CHUNK_OVERLAP

    logger.info(f"Chunked '{extracted.filename}' → {len(chunks)} chunks")
    return chunks
