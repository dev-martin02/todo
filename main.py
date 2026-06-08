from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from features.calendar.events import CalendarActions
from util.authorize import authorize
from features.calendar.util import easy_time



def main():
  
  time = easy_time(start="2026-06-08 1pm", end="2026-06-08 2pm")

  try:
    creds = authorize()
    service = build("calendar", "v3", credentials=creds)

    actions = CalendarActions(service)
    # Call the Calendar API
    events_result =  actions.create_event("Test Event", time)

    print(events_result)
  except HttpError as error:
    print(f"An error occurred: {error}")


if __name__ == "__main__":
  main()