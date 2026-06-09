from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from features.calendar.events import CalendarActions
from util.authorize import authorize
from features.calendar.util import easy_time
import typer

app = typer.Typer()

try:
  creds = authorize()
  service = build("calendar", "v3", credentials=creds)
  actions = CalendarActions(service)

  @app.command()
  def events():
    events = actions.get_events()
    for event in events:
      typer.echo(f"Event: {event['title']} - {event['start']} - {event['end']}")

  @app.command()
  def add(name: str, start: str, end: str):
    time = easy_time(start=start, end=end)
    actions.create_event(name, time)
    typer.echo(f"Event {name} created successfully")

except HttpError as error:
  typer.echo(f"An error occurred: {error}")


if __name__ == "__main__":
  app()