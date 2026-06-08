from datetime import datetime
from features.calendar.types import Time
from dataclasses import dataclass

@dataclass
class easy_time:
  start: str
  end: str
  all_day: bool = False


def to_rfc_time(date):
  date = datetime.strptime(date, "%Y-%m-%d %I%p").astimezone().isoformat()
  time = Time(dateTime=date, timeZone="America/Los_Angeles")
  return time


class normalize_time(easy_time):
  def __init__(self, start, end, all_day):
    self.start = to_rfc_time(start)
    self.end = to_rfc_time(end)
    self.all_day = all_day