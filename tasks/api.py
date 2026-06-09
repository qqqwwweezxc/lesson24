from ninja import Router
from typing import List
from .models import Task
from .schema import (
    TaskSchema,
    TaskCreateSchema,
    TaskUpdateSchema
)


router = Router()


@router.get('/', response=List[TaskSchema])
def get_tasks(request, status: str = None, order_by:str = None):

    tasks = Task.objects.all()

    if status:
        tasks = tasks.filter(status=status)

    if order_by:
        tasks = tasks.order_by(order_by)

    return tasks


@router.post('/')
def create_task(request, payload: TaskCreateSchema):
    task = Task.objects.create(
        title=payload.title,
        description=payload.description,
        due_date=payload.due_date,
        user=request.user,
    )

    return {"success": True, "id": task.id}


@router.get("/{task_id}", response=TaskSchema)
def get_task(request, task_id: int):

    return Task.objects.get(id=task_id)


@router.put("/{task_id}")
def update_task(request, task_id: int, payload: TaskUpdateSchema):

    task = Task.objects.get(id=task_id)

    for attr, value in payload.dict(exclude_unset=True).items():
        setattr(task, attr, value)

    task.save()

    return {"success": True}


@router.delete("/{task_id}")
def delete_task(request, task_id: int):

    task = Task.objects.get(id=task_id)
    task.delete()

    return {"success": True}