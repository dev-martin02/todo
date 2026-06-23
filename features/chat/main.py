from datetime import date
from rich.columns import Columns
from rich.panel import Panel
from rich.console import Console
from features.chat.util import create_table, extract_calendar_information, extract_tasks_information, goal_color
from features.calendar.events import CalendarActions
from features.tasks.tasks import TasksActions

console = Console()
user_name = "Martin"  

def welcome_msg(actions: CalendarActions, tasks_actions: TasksActions):
  console.print(f"\n[bold]Welcome back, [green]{user_name}[/]![/]\n[dim]Let's get things done.[/]\n")
  
  events_list = actions.get_events()

  if len(events_list) == 0:
    events = [("No events scheduled for the next few days 😊", "")]
  else:
    events = extract_calendar_information(events_list)
  events_table = create_table(events)

  

  tasks_list = tasks_actions.get_tasks()
  if len(tasks_list) == 0:
    tasks = [("No tasks to complete 😊", "")]
  else:
    tasks = extract_tasks_information(tasks_list)
  tasks_table = create_table(tasks)


  goals_data = [("Finish README", date(2026, 6, 27)), ("Prepare slides", date(2026, 7, 10)), ("Reply to emails", date(2026, 9, 1))]
  goals = [(title, due.strftime("%b %d")) for title, due in goals_data]
  goal_colors = [goal_color(due) for _, due in goals_data]
  goals_table = create_table(goals, goal_colors)

  panels = [
    (events_table, "[cyan]📅 Upcoming Events[/]", "cyan"),
    (tasks_table, "[green]✓ Tasks[/]", "green"),
    (goals_table, "[orange1]🎯 Goals[/]", "orange1"),
  ]

  height = max(len(console.render_lines(table)) for table, _, _ in panels) + 2
  
  console.print(Columns([
    Panel(table, title=title, border_style=border, height=height) for table, title, border in panels
  ], expand=True))

  menu = "[blue]1[/] View Calendar    [green]2[/] View Tasks    [yellow]3[/] Add Event    [yellow]4[/] Add Task    5 Search    [red]0[/] Quit"
  console.print(Panel(menu, title="[magenta]✦ What would you like to do?[/]", border_style="grey37"))  