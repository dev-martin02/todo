from rich.columns import Columns
from rich.panel import Panel
from rich.console import Console
from features.chat.util import create_table
from features.calendar.events import CalendarActions
console = Console()

def welcome_msg(actions: CalendarActions):
  console.print("\n[bold]Welcome back, [green]Martin[/]![/]\n[dim]Let's get things done.[/]\n")
  events_list = actions.get_events()
  if len(events_list) == 0:
    events = ["It seems like you have no events scheduled for the next few days 😊"]
  else:
    events = [event['summary'] + " - " + event['start'] + " - " + event['end'] for event in events_list]
  events_table = create_table(events)
  
  tasks = ["☐ Finish README", "[red]High[/]", "☐ Prepare slides", "[yellow]Medium[/]", "☐ Reply to emails", "[blue]Low[/]"]
  tasks_table = create_table(tasks)

  goals = ["🎯 Finish README", "[red]High[/]", "🎯 Prepare slides", "[yellow]Medium[/]", "🎯 Reply to emails", "[blue]Low[/]"]
  goals_table = create_table(goals)

  console.print(Columns([
    Panel(events_table, title="[cyan]📅 Upcoming Events[/]", border_style="grey37"),
    Panel(tasks_table , title="[green]✓ Tasks[/]", border_style="grey37"),
    Panel(goals_table, title="[blue]🎯 Goals[/]", border_style="grey37"),
  ], expand=True))

  menu = "[blue]1[/] View Calendar    [green]2[/] View Tasks    [yellow]3[/] Add Event    [yellow]4[/] Add Task    5 Search    [red]0[/] Quit"
  print(Panel(menu, title="[magenta]✦ What would you like to do?[/]", border_style="grey37"))  