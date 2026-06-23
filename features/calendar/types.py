from pydantic import BaseModel

class Time(BaseModel):
    dateTime: str
    timeZone: str = "America/Los_Angeles"

# ! there are 2 ways to set the time: all day or by hours, so far you only have one
class Event_body(BaseModel):
    summary: str # Name of event
    start : Time 
    end: Time
    location: str | None = None
    description: str | None = None

class Event(BaseModel):
    summary: str
    start: str
    end: str
    description: str | None = None
    location: str | None = None