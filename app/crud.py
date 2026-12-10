from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Task, TaskStatus
from app.schemas import TaskCreate, TaskUpdate

def create_task(db: Session, task_data: TaskCreate) -> Task:
    task = Task(**task_data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: int) -> Task | None:
    return db.get(Task, task_id)



def list_tasks(
    db: Session,
    status: TaskStatus | None = None,
    skip: int = 0,
    limit: int = 10,
) -> list[Task]:
    query = select(Task).order_by(Task.id)

    if status is not None:
        query = query.where(Task.status == status)

    query = query.offset(skip).limit(limit)

    return list(db.scalars(query).all())



def update_task(db: Session, task: Task, task_data: TaskUpdate) -> Task:
    for field, value in task_data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()