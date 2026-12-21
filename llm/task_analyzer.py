from llm.client import ask_llm
from conversation.task_draft import TaskDraft
from brain.task_manager import create_task, update_task, get_tasks, archive_task
from voice.transcriber import transcribe

import json

def analyze_task(user_input):
    """Converts natural language into TaskDraft"""
    prompt = f"""
You are a task management assistant.

Analyze this user request:

{user_input}

Valid actions are:
- create
- read
- update
- archive

Return ONLY valid JSON.
Do not add markdown.
Do not add explanations.

The JSON must have exactly these fields:

{{
    "action":"..."
    "title": null,
    "description": null,
    "current_title": null,
    "new_title": null,
    "new_description": null
    "list": "incoming_orders"
}}

Rules:
- For create:
    - title = task title
    - description = task description if any
- For update:
    - current_title = existing task name
    - new_title = new task name if changing
    - new_description = new description if changing
- For read:
    - only action and list matter
- For archive:
    - title = task to archive

For update:
    - Only use new_title when the user explicitly wants to rename a task
    - Only use new_description when the user explicitly want to change the description
For archive:
    - Use archive when the user says:
     - complete
     - finish
     - done
     - mark as finished
     - close
     - move to completed
For archive actions:
- Extract only the task name into "title".
- Remove command words like:
  archive, complete, finish, done, close, mark as complete.
Use null for unused fields
"""
    response = ask_llm(prompt)
    data = json.loads(response)

    draft = TaskDraft()
    draft.action = data['action']
    draft.title = data['title']
    draft.description = data['description']
    draft.current_title = data['current_title']
    draft.new_title = data['new_title']
    draft.new_description = data['new_description']
    draft.list = data['list']
    return draft

def task_completed():
    print('Task Completed')


if __name__ == "__main__":
    text = transcribe('test_audio.wav')
    draft = analyze_task(text)
    draft.show()
    if draft.action == 'create':
        create_task(draft.title, draft.description)
        task_completed()
    elif draft.action == 'update':
        print(f'title: {draft.current_title} \nnew-title: {draft.new_title} \nnew-description: {draft.new_description}')
        update_task(draft.current_title, draft.new_title, draft.new_description)
        task_completed()
    elif draft.action == 'read':
        tasks = get_tasks()
        print('=== Active Tasks ===')
        for task in tasks:
            print(f'Title: {task["name"]} \nDescription: {task["desc"]} \n')
        task_completed()
    elif draft.action == 'archive':
        archive_task(draft.title)
        task_completed()
    else:
        print('Invalid action type, check response from AI API')
