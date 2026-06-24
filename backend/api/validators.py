from pydantic import BaseModel, field_validator


class QueryRequest(BaseModel):
    question: str

    @field_validator("question")
    @classmethod
    def validate_question(cls, v):
        v = v.strip()
        if not v:
            raise ValueError("Question cannot be empty")
        if len(v) < 3:
            raise ValueError("Question too short")
        if len(v) > 2000:
            raise ValueError("Question too long (max 2000 characters)")
        return v


class DeleteRequest(BaseModel):
    doc_id: str

    @field_validator("doc_id")
    @classmethod
    def validate_doc_id(cls, v):
        if not v or len(v) < 5:
            raise ValueError("Invalid document ID")
        return v
