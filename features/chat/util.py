import random
from asyncio import Task
from datetime import datetime, date
from rich.table import Table

def format_event_time(start: str, end: str) -> str:
  if "T" not in start:
    return datetime.strptime(start, "%Y-%m-%d").strftime("%b %d, %Y")
  start_dt = datetime.fromisoformat(start)
  end_dt = datetime.fromisoformat(end)
  if start_dt.date() == end_dt.date():
    return f"{start_dt.strftime('%b %d, %I:%M %p')} - {end_dt.strftime('%I:%M %p')}"
  return f"{start_dt.strftime('%b %d, %I:%M %p')} - {end_dt.strftime('%b %d, %I:%M %p')}"

def extract_calendar_information(events: list[dict]):
  return [(event['title'], format_event_time(event['start'], event['end'])) for event in events]

def goal_color(due: date) -> str:
  days_left = (due - date.today()).days
  if days_left <= 7:
    return "red"
  if days_left <= 30:
    return "yellow"
  return "green"

def extract_tasks_information(tasks: list[Task]):
  return [(task.title, " · ".join(x for x in [task.due, task.notes] if x)) for task in tasks]

def create_table(content, colors=None):
  table = Table.grid(padding=(0, 1))
  table.add_column()
  for i, (title, detail) in enumerate(content[:3]):
    color = colors[i % len(colors)] if colors else f"color({random.randint(1, 255)})"
    table.add_row(f"[{color}]●[/] [bold white]{title}[/]")
    if detail:
      table.add_row(f"  [dim]{detail}[/]")
    table.add_row("")
  if len(content) > 3:
    table.add_row(f"[dim]{len(content) - 3} more …[/]")
  return table
