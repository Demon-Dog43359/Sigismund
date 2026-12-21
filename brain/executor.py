from brain.task_manager import (
    create_task,
    get_tasks,
    update_task,
    archive_task
)


def execute_task(draft):
    """Executes an action based on the TaskDraft."""

    if draft.action == "create":
        return create_task(
            draft.title,
            draft.description
        )

    elif draft.action == "read":
        tasks = get_tasks()
        print('=== Incoming Orders ===')
        for task in tasks:
            print(f"Title: {task['name']} \nDescription: {task['desc']}")
        return None

    elif draft.action == "update":
        return update_task(
            draft.current_title,
            draft.new_title,
            draft.new_description
        )

    elif draft.action == "archive":
        return archive_task(
            draft.title
        )

    else:
        raise ValueError(
            f"Unknown action: {draft.action}"
        )
