from datetime import datetime
from features.calendar.types import Time, Event_body
from dataclasses import dataclass
import json
from util.ai import AI

@dataclass
class easy_time:
  start: str
  end: str
  all_day: bool = False


def to_rfc_time(date):
  date = datetime.strptime(date, "%Y-%m-%d %I:%M%p").astimezone().isoformat()
  time = Time(dateTime=date, timeZone="America/Los_Angeles")
  return time


class normalize_time(easy_time):
  def __init__(self, start, end, all_day):
    self.start = to_rfc_time(start)
    self.end = to_rfc_time(end)
    self.all_day = all_day

# Extract the name, start, end and description from the sentence using AI
def extract_event_info(sentence: str) -> list[Event_body]:

  event_schema = {
      "type": "json_schema",
      "json_schema": {
          "name": "events",
          "schema": {
              "type": "object",
              "properties": {
                  "events": {
                      "type": "array",
                      "items": {
                          "type": "object",
                          "properties": {
                              "summary": {"type": "string"},
                              "start": {"type": "string"},
                              "end": {"type": "string"},
                              "description": {
                                  "type": ["string", "null"]
                              },
                              "location": {
                                  "type": ["string", "null"]
                              },
                          },
                          "required": ["summary", "start", "end", "description", "location"]
                      },
                  }
              },
              "required": ["events"]
          },
      }
  }


  system_prompt = f"""
  You are a helpful assistant that extracts events from the sentence and returns a JSON object with a single key "events", whose value is an array of event objects. If there is no event, return {{"events": []}}.

  Key Points:
  - today is {datetime.now().strftime("%Y-%m-%d")}
  - The sentence is a description of an event.
  - Each event object has the keys: summary, start, end, description, location.
  - The summary is the name of the event (if necessary provide a good name for the event based on the sentence).
  - The start is the start time of the event in the format of %Y-%m-%d %I:%M%p
  - The end is the end time of the event in the format of %Y-%m-%d %I:%M%p.
  - If the event is all day, the start and end time should be the same.
  - The description is the description of the event.
  - The location is the location of the event.

  DON'T MAKE UP ANY INFORMATION, ONLY USE THE INFORMATION PROVIDED IN THE SENTENCE.
  DO NOT RETURN ANYTHING ELSE THAN THE JSON OBJECT.
  """

  ai = AI(system_prompt=system_prompt)
  response = ai.generate_response(sentence, event_schema)
  return json.loads(response)

