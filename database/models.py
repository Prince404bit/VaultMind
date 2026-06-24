from sqlalchemy import Column, String, Integer, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

from database.database import Base

def new_uuid():
    return str(uuid.uuid4())

class Document(Base):
    __tablename__ = "documents"

    id         = Column(String, primary_key=True, default=new_uuid)
    filename   = Column(String, nullable=False)
    owner      = Column(String, default="local_user")
    pages      = Column(Integer, default=0)
    file_path  = Column(String, nullable=False)
    version    = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    chunks = relationship("Chunk", back_populates="document", cascade="all, delete")


class Chunk(Base):
    __tablename__ = "chunks"

    chunk_id    = Column(String, primary_key=True, default=new_uuid)
    document_id = Column(String, ForeignKey("documents.id"), nullable=False)
    page_number = Column(Integer, default=0)
    text        = Column(Text, nullable=False)
    created_at  = Column(DateTime, default=datetime.utcnow)

    document  = relationship("Document", back_populates="chunks")
    embedding = relationship("Embedding", back_populates="chunk", uselist=False, cascade="all, delete")


class Embedding(Base):
    __tablename__ = "embeddings"

    chunk_id         = Column(String, ForeignKey("chunks.chunk_id"), primary_key=True)
    vector_reference = Column(String, nullable=False)
    created_at       = Column(DateTime, default=datetime.utcnow)

    chunk = relationship("Chunk", back_populates="embedding")


class ChatHistory(Base):
    __tablename__ = "chat_history"

    id                 = Column(String, primary_key=True, default=new_uuid)
    question           = Column(Text, nullable=False)
    answer             = Column(Text, nullable=False)
    confidence_score   = Column(Float, default=0.0)
    verification_label = Column(String, default="Unverified")
    created_at         = Column(DateTime, default=datetime.utcnow)
