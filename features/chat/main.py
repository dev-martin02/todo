from rich.columns import Columns
from rich.panel import Panel
from rich.console import Console
from main import create_table

console = Console()

def welcome_msg():
  console.print("\n[bold]Welcome back, [green]Martin[/]![/]\n[dim]Let's get things done.[/]\n")

  events = ["🟢 Team Standup", "[dim]Today 10:00 AM[/]", "🟡 Project Review", "[dim]Today 2:00 PM[/]", "🟣 Dentist Appointment", "[dim]Tomorrow 9:30 AM[/]"]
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