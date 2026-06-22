from pydantic import BaseModel

class Task_Google_body(BaseModel):
    title: str
    id: str
    status: str
    due: str | None = None
    notes: str | None = None
    updated: str | None = None

class Task(BaseModel):
    title: str
    due: str | None = None
    notes: str | None = None