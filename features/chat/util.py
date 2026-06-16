from rich.table import Table

def create_table(content):
  table = Table.grid(expand=True, padding=(0,1))
  table.add_column(ratio=2)
  table.add_column(justify="right", ratio=1)
  for item in content:
    table.add_row(item)
  return table  