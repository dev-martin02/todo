from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from features.calendar.events import CalendarActions
from util.authorize import authorize
from features.calendar.util import easy_time, extract_event_info
import typer
from typing import List
from features.chat.main import welcome_msg  # type: ignore

app = typer.Typer()
try:
  creds = authorize()
  service = build("calendar", "v3", credentials=creds)
  actions = CalendarActions(service)
except HttpError as error:
  typer.echo(f"An error occurred: {error}")


# Create a chat interface for the calendar
@app.callback(invoke_without_command=True)
def chat_interface(ctx: typer.Context):
  if ctx.invoked_subcommand is None:
    while True:
      welcome_msg()
      user_input = typer.prompt("What would you like to do?")
      if user_input == "exit":
        break

@app.command()
def events():
  events = actions.get_events()
  for event in events:
    typer.echo(f"Event: {event['title']} - {event['start']} - {event['end']}")


@app.command()
def add(words: List[str]):
  sentence = " ".join(words)
  events = extract_event_info(sentence)

  for event in events['events']:
    time = easy_time(start=event['start'], end=event['end'])
    actions.create_event(event['summary'], time)
    typer.echo(f"Event {event['summary']} created successfully")

if __name__ == "__main__":
  app()

 # Create strong and varied sample sentences to robustly test the extract_event_info function.
  # test_sentences = [
  #   "Dentist appointment at 456 Main St on Friday from 2:30 PM to 3:15 PM. Reminder: bring insurance card.",
  #   "Project kickoff call with Acme Corp, June 21st, 2024, 9:00 AM - 10:30 AM. Zoom link to be sent.",
  #   "Sarah's birthday party all day next Saturday. Venue: Woodland Park, BBQ and games.",
  #   "Submit quarterly report by July 5, 2024 (all day deadline). Description: Finance Q2 reporting to head office.",
  #   "Lunch with Alice at Cafe Lumen, Thursday, 12:00 PM to 1:00 PM. Talk about summer internship.",
  #   "Yoga class at the gym, every Monday and Wednesday, 6:00 PM - 7:00 PM. Bring water and mat.",
  #   "Doctor follow-up on July 22, 2024 at 8:45 AM. Don't eat for 12 hours beforehand.",
  #   "Team brainstorming session, conference room B, 3:00 PM to 5:00 PM this Friday. Review new product ideas."
  # ]

  # test_multiple_events = "Test day on monday for biology !!! and I have to go to the gym tomorrow at 6 AM to 7 AM."
  # print(extract_event_info(test_multiple_events))