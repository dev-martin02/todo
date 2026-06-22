from googleapiclient.errors import HttpError
from features.tasks.types import Task_Google_body, Task

tasks_keys = Task_Google_body.model_fields.keys() 

class TasksActions:
    def __init__(self, task):
      self.task = task
      self.list_id = self.task.tasklists().list(maxResults=10).execute().get("items", [])[0]["id"]

    def get_tasks(self):
        try:
            results = self.task.tasks().list(tasklist=self.list_id).execute()
            data = results.get("items", [])

            return [Task_Google_body(**{k: task.get(k) for k in tasks_keys}) for task in data]
        except HttpError as err:
            return err

    def create_task(self, task: Task):
        try: 
            body = Task(title=task["title"], due=task["due"], notes=task["notes"])
            return self.task.tasks().insert( tasklist=self.list_id,body=body.model_dump(exclude_none=True)).execute()

        except HttpError as err:
            return err
    def delete_task(self, id: str):
        return self.task.delete(taskListId="primary", taskId=id).execute()
    def update_task(self, id: str, name: str):
        return self.task.update(taskListId="primary", taskId=id, body=name).execute()