from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from features.calendar.events import CalendarActions
from features.tasks.util import extract_task_info
from util.authorize import authorize
from features.calendar.util import easy_time, extract_event_info
import typer
from typing import List
from features.chat.main import welcome_msg  
from features.tasks.tasks import TasksActions

app = typer.Typer()
try:
  creds = authorize()
  calendar_service = build("calendar", "v3", credentials=creds)
  tasks_service = build("tasks", "v1", credentials=creds)
  calendar_actions = CalendarActions(calendar_service)
  tasks_actions = TasksActions(tasks_service)

except HttpError as error:
  typer.echo(f"An error occurred: {error}")


# Create a chat interface for the calendar
@app.callback(invoke_without_command=True)
def chat_interface(ctx: typer.Context):
  if ctx.invoked_subcommand is None:
    while True:
      welcome_msg(calendar_actions)
      user_input = typer.prompt("What would you like to do?")
      if user_input == "exit":
        break

@app.command()
def show(words: List[str]):
  if words[0].lower() == "c":
    action = 'calendar'
  elif words[0].lower() == "t":
    action = 'task'
  else:
    action = ''

  if action == 'calendar':
    events = calendar_actions.get_events()
    for event in events:
      typer.echo(f"Event: {event['title']} - {event['start']} - {event['end']}")

  elif action == 'task':
    tasks = tasks_actions.get_tasks()
    for task in tasks:
      typer.echo(f"Task: {task.title} - {task.due} - {task.notes}")
  else:
    typer.echo("Invalid action")

@app.command()
def add(words: List[str]):
  
  if words[0].lower() == "c":
    action = 'calendar'
  elif words[0].lower() == "t":
    action = 'task'
  else:
    action = ''

  if action == 'calendar':
    sentence = " ".join(words)
    events = extract_event_info(sentence)

    for event in events['events']:
      time = easy_time(start=event['start'], end=event['end'])
      calendar_actions.create_event(event['summary'], time)
      typer.echo(f"Event {event['summary']} created successfully")

  elif action == 'task':
    sentence = " ".join(words)
    tasks = extract_task_info(sentence)   

    for task in tasks['tasks']:
      print(task)
      tasks_actions.create_task(task = task)
      typer.echo(f"Task {task['title']} created successfully")
  else:
    typer.echo("Invalid action")

if __name__ == "__main__":
  app()