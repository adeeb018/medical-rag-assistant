from pydantic import BaseModel


class AskRequest(BaseModel):
    question: str


class Source(BaseModel):
    source: str
    page: int
    heading: str


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]