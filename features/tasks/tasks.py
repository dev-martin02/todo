from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from pydantic import BaseModel



class Task(BaseModel):
    title: str
    id: str
    status: str
    due: str | None = None
    notes: str | None = None
    updated: str | None = None
tasks_keys = Task.model_fields.keys()

class TasksActions:
    def __init__(self, task):
      self.task = task
      self.list_id = self.task.tasklists().list(maxResults=10).execute().get("items", [])[0]["id"]
    def get_tasks(self):
        try:
            results = self.task.tasks().list(tasklist=self.list_id).execute()
            data = results.get("items", [])

            tasks_list = [Task(**{k: task.get(k) for k in tasks_keys}) for task in data]
            print(tasks_list)
            # return [task['summary'] for task in tasks]
        except HttpError as err:
            return err

    def create_task(self, name: str):
        return self.task.insert(taskListId="primary", body=name).execute()
    def delete_task(self, id: str):
        return self.task.delete(taskListId="primary", taskId=id).execute()
    def update_task(self, id: str, name: str):
        return self.task.update(taskListId="primary", taskId=id, body=name).execute()