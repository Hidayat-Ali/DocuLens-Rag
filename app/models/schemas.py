from pydantic import BaseModel, Field, field_validator

class QuestionRequest(BaseModel):
    question: str = Field(
                min_length=1,
                max_length=2000,
                description="The question to be answered based on the PDF content.")
    
    @field_validator("question")
    @classmethod
    def validate_question(cls, value):
        if not value.strip():
            raise ValueError("Question cannot be empty or contain only spaces")
        return value.strip()

class AnswerResponse(BaseModel):
    question: str
    answer: str

