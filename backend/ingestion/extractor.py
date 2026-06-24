import os
from dataclasses import dataclass, field
from typing import List

from backend.logger import get_logger

logger = get_logger(__name__)


@dataclass
class ExtractedPage:
    page_number: int
    text: str


@dataclass
class ExtractedText:
    document_id: str
    filename: str
    pages: List[ExtractedPage] = field(default_factory=list)

    @property
    def total_pages(self) -> int:
        return len(self.pages)

    @property
    def full_text(self) -> str:
        return "\n".join(p.text for p in self.pages)


def extract_text(file_path: str, document_id: str, filename: str) -> ExtractedText:
    _, ext = os.path.splitext(filename.lower())
    if ext == ".pdf":
        return _extract_pdf(file_path, document_id, filename)
    elif ext == ".txt":
        return _extract_txt(file_path, document_id, filename)
    elif ext == ".docx":
        return _extract_docx(file_path, document_id, filename)
    else:
        raise ValueError(f"Unsupported file type: {ext}")


def _extract_pdf(file_path: str, document_id: str, filename: str) -> ExtractedText:
    from PyPDF2 import PdfReader
    reader = PdfReader(file_path)
    pages = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        pages.append(ExtractedPage(page_number=i + 1, text=text.strip()))
    logger.info(f"PDF extracted: {filename} — {len(pages)} pages")
    return ExtractedText(document_id=document_id, filename=filename, pages=pages)


def _extract_txt(file_path: str, document_id: str, filename: str) -> ExtractedText:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    pages = [ExtractedPage(page_number=1, text=text.strip())]
    logger.info(f"TXT extracted: {filename}")
    return ExtractedText(document_id=document_id, filename=filename, pages=pages)


def _extract_docx(file_path: str, document_id: str, filename: str) -> ExtractedText:
    from docx import Document
    doc = Document(file_path)
    full_text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    pages = [ExtractedPage(page_number=1, text=full_text.strip())]
    logger.info(f"DOCX extracted: {filename}")
    return ExtractedText(document_id=document_id, filename=filename, pages=pages)
