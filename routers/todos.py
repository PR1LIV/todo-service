from fastapi import APIRouter
from exceptions.handlers import ItemNotFoundException
import logging
from models import (
    TodoCreate,
    TodoResponse,
    TodoUpdate
)

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)

todos = {}
current_id = 1


@router.post("/", response_model=TodoResponse)
def create_todo(todo: TodoCreate):

    global current_id

    logger.info("Calling POST /todos")

    new_todo = TodoResponse(
        id=current_id,
        title=todo.title,
        description=todo.description,
        priority=todo.priority,
        completed=False
    )

    todos[current_id] = new_todo
    current_id += 1

    logger.info(f"Todo created: {new_todo.id}")

    return new_todo


@router.get("/", response_model=list[TodoResponse])
def get_todos():

    logger.info("Calling GET /todos")

    logger.info(
        f"Returned todos count: {len(todos)}"
    )

    return list(todos.values())


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):

    logger.info(
        f"Calling GET /todos/{todo_id}"
    )

    todo = todos.get(todo_id)

    if not todo:
        raise ItemNotFoundException(todo_id)

    return todo


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
        todo_id: int,
        updated_data: TodoUpdate
):

    logger.info(
        f"Calling PUT /todos/{todo_id}"
    )

    todo = todos.get(todo_id)

    if not todo:
        raise ItemNotFoundException(todo_id)

    update_dict = updated_data.dict(
        exclude_unset=True
    )

    updated_todo = todo.copy(
        update=update_dict
    )

    todos[todo_id] = updated_todo

    return updated_todo


@router.delete("/{todo_id}")
def delete_todo(todo_id: int):

    logger.info(
        f"Calling DELETE /todos/{todo_id}"
    )

    if todo_id not in todos:

        raise ItemNotFoundException(todo_id)

    del todos[todo_id]

    return {
        "message":
            f"Todo {todo_id} deleted"
    }