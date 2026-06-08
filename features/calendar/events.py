# Get all events from the calendar
from features.calendar.types import Event_body
from features.calendar.util import normalize_time, easy_time


class CalendarActions:
    def __init__(self, event):
      self.event = event.events()

    def get_events(self):
        self.event.list(
            calendarId = "primary",
        ).execute()

    # Create a new event in the calendar
    def create_event(self, name: str, time : easy_time ):
        regular_time = normalize_time(time.start, time.end, time.all_day)

        body = Event_body(summary=name, start = regular_time.start, end = regular_time.end)

        self.event.insert(
            calendarId = "primary",
            body=body.model_dump(exclude_none=True)
        ).execute()


    # Delete an event from the calendar 
    def delete_event():
        pass

# update an event in the calendar
    def update_event():
        pass


