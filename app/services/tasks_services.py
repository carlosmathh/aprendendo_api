from app.db.fake_db import TASK_ID_COUNTER, TASKS_DB, ROLE_ADMIN, ROLE_USER
from app.schemas.tasks_schemas import Task
from app.exceptions import (
    TaskNotFoundError,
    TaskPermissionError,
    InsertDataError,
)
from app.services.utils import valid_data


def create_tasks_service(title: str, description: str, user_id: int):
    valid_data(title, 3, 50)
    valid_data(description, 5, 500)

    global TASK_ID_COUNTER

    if user_id is None:
        raise InsertDataError()

    check_title_repeated(title, user_id, None)

    task_add = Task(
        id=TASK_ID_COUNTER, title=title, description=description, user_id=user_id
    )
    task_dict = task_add.model_dump()
    TASKS_DB.append(task_dict)

    TASK_ID_COUNTER += 1

    return task_dict


def get_tasks_service(id_task: int | None, id_user: int, role: str):

    if id_task is not None:
        task = looping_id_tasks(id_task)
        error_not_found_task(task)

        assert task is not None

        if not is_admin(role) and task["user_id"] != id_user:
            raise TaskPermissionError()
        return task

    if is_admin(role):
        return TASKS_DB.copy()

    return [d for d in TASKS_DB if d["user_id"] == id_user]


def delete_task(id_task: int, user_id: int, role: str):
    task_delete = looping_id_tasks(id_task)
    error_not_found_task(task_delete)
    have_access = is_admin(role)

    assert task_delete is not None

    if not have_access and task_delete["user_id"] != user_id:
        raise TaskPermissionError()

    TASKS_DB.remove(task_delete)

    return task_delete


def update_task_service(
    id_task: int,
    title: str | None,
    description: str | None,
    user_id: int,
    role: str,
):
    task = looping_id_tasks(id_task)

    error_not_found_task(task)
    assert task is not None

    if not is_admin(role) and task["user_id"] != user_id:
        raise TaskPermissionError()

    if title is not None:
        valid_data(title, 3, 50)

    if description is not None:
        valid_data(description, 5, 500)

    if title is None and description is None:
        raise InsertDataError("Title and description not have content")

    assert title is not None
    check_title_repeated(title, user_id, id_task)

    return update_task_fields(task, title, description)


def update_task_fields(data: dict, title: str | None, description: str | None):
    if title is not None:
        data["title"] = title

    if description is not None:
        data["description"] = description
    return data


def is_admin(role: str) -> bool:
    return role == ROLE_ADMIN


def error_not_found_task(task_delete):
    if task_delete is None:
        raise TaskNotFoundError()


def looping_id_tasks(id_task):
    task_delete = next((d for d in TASKS_DB if d["id"] == id_task), None)
    return task_delete


def check_title_repeated(title: str, user_id: int, task_id: int | None):
    clean_title = title.strip().lower()

    # is_not_repeat = any(d for d in TASKS_DB if clean_title == d["title"].strip().lower() and d['user_id'] == user_id)

    for d in TASKS_DB:
        if d is not None and d["id"] == task_id:
            continue

        if d["user_id"] == user_id and clean_title == d["title"].strip().lower():
            raise InsertDataError(f"Task with the title {title} already exits")
