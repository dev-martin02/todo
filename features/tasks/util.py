from pydantic import BaseModel
from util.ai import AI
from features.tasks.types import Task
import json
from datetime import datetime

class Task_schema(BaseModel):
    tasks: list[Task]   

def extract_task_info(sentence: str) -> list[Task]:
#FIX THIS PROMPT TO HANDLE THE DUE DATE PROPERLY, WITH WORDS LIKE "tomorrow", "next week", "next month", "next year", etc.
    system_prompt = f"""
    You are a helpful assistant that extracts tasks from a sentence and returns a JSON object with a single key "tasks", whose value is an array of tasks objects. If there is no task, return {{"tasks": []}}, your job is to i.

    Key Points:
    - today is {datetime.now().strftime("%Y-%m-%d")}
    - The sentence is a description of a task.
    - The title is the name of the task.
    - The due is the due date of the task.
    - THE DUE DATE SHOULD BE IN THE FORMAT OF %Y-%m-%d.
    - The description is the description of the task.

    DON'T MAKE UP ANY INFORMATION, ONLY USE THE INFORMATION PROVIDED IN THE SENTENCE.
    IF more than one task is present in the sentence, return an array of task objects.
    DO NOT RETURN ANYTHING ELSE THAN THE JSON OBJECT.
    """                                                                     
    ai = AI(system_prompt=system_prompt)

    response = ai.generate_response(sentence, Task_schema)
    return json.loads(response)