from llm.client import ask_llm
from conversation.task_draft import TaskDraft
from brain.task_manager import create_task
import json

def analyze_task(user_input):
    """Converts natural language into TaskDraft"""
    prompt = f"""
You are a task management assistant.

Analyze this user request:

{user_input}

Return ONLY valid JSON.
Do not add markdown.
Do not add explanations.

The JSON must have exactly these fields:

{{
    "title": "task title",
    "description": "task description or null",
    "list": "incoming_orders"
}}
"""
    response = ask_llm(prompt)
    data = json.loads(response)

    draft = TaskDraft()
    draft.title = data['title']
    draft.description = data['description']
    draft.list = data['list']

    return draft


if __name__ == "__main__":
    draft = analyze_task(input("> "))
    draft.show()
    if draft.is_complete():
        create_task(draft.title, draft.description)
