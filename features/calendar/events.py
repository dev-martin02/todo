# Get all events from the calendar
from features.calendar.types import Event_body
from features.calendar.util import normalize_time, easy_time
import datetime


class CalendarActions:
    def __init__(self, event):
      self.event = event.events()
    def get_events(self):
        now = datetime.datetime.now(tz=datetime.timezone.utc).isoformat()

        result = self.event.list(calendarId="primary"
        , timeMin=now, maxResults=100, singleEvents=True, orderBy="startTime"
        ).execute()

        return [
            {
                "title": event.get("summary", "(no title)"),
                "start": event["start"].get("dateTime", event["start"].get("date")),
                "end": event["end"].get("dateTime", event["end"].get("date")),
                "id": event["id"],
            }
            for event in result.get("items", [])
        ]

    # Create a new event in the calendar
    def create_event(self, name: str, time : easy_time ):
        regular_time = normalize_time(time.start, time.end, time.all_day)

        body = Event_body(summary=name, start = regular_time.start, end = regular_time.end)

        return self.event.insert(
            calendarId = "primary",
            body=body.model_dump(exclude_none=True)
        ).execute()


    # Delete an event from the calendar 
    def delete_event():
        pass

# update an event in the calendar
    def update_event():
        pass


