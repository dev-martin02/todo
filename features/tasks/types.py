from pydantic import BaseModel

class Task(BaseModel):
    title: str
    id: str
    status: str
    due: str | None = None
    notes: str | None = None
    updated: str | None = None