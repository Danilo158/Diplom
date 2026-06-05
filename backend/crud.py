from sqlalchemy.orm import Session
from datetime import datetime

import models
import schemas
import security

from models import Task


def find_least_loaded_employee(db: Session):

    employees = db.query(
        models.User
    ).filter(
        models.User.role == "employee"
    ).all()

    if not employees:
        return None

    best_employee = None
    min_tasks = None

    for employee in employees:

        active_tasks = db.query(
            models.Task
        ).filter(
            models.Task.assignee_id == employee.id,
            models.Task.status != "completed"
        ).count()

        if min_tasks is None or active_tasks < min_tasks:

            min_tasks = active_tasks
            best_employee = employee

    return best_employee


def create_task(
    db: Session,
    task,
    manager_id
):

    employee = find_least_loaded_employee(db)

    if employee is None:
        raise Exception(
            "No employees found"
        )

    new_task = Task(
        title=task.title,
        description=task.description,
        deadline=task.deadline,
        priority=task.priority,
        creator_id=manager_id,
        assignee_id=employee.id
    )

    db.add(new_task)

    db.commit()

    db.refresh(new_task)

    if task.priority == "high":
        create_subtasks(
            db,
            new_task
        )

    return new_task


def create_user(
    db: Session,
    user: schemas.UserCreate
):

    hashed = security.get_password_hash(
        user.password
    )

    db_user = models.User(
        email=user.email,
        password=hashed,
        full_name=user.full_name,
        department=user.department,
        role=user.role
    )

    db.add(db_user)

    db.commit()

    db.refresh(db_user)

    return db_user


def get_user_by_email(
    db: Session,
    email: str
):
    return db.query(
        models.User
    ).filter(
        models.User.email == email
    ).first()


def create_subtasks(
    db: Session,
    parent_task: Task
):

    parts = [
        "Планування",
        "Реалізація",
        "Тестування"
    ]

    for p in parts:

        sub = Task(
            title=p,

            parent_id=parent_task.id,

            creator_id=parent_task.creator_id,

            assignee_id=parent_task.assignee_id,

            deadline=parent_task.deadline,

            priority="medium"
        )

        db.add(sub)

    db.commit()


def complete_task(
    db: Session,
    task_id: int
):

    task = db.query(
        Task
    ).filter(
        Task.id == task_id
    ).first()

    if not task:
        return

    task.status = "completed"

    task.completed_at = datetime.now()

    db.commit()

    if task.parent_id:
        check_parent(
            db,
            task.parent_id
        )


def check_parent(
    db: Session,
    parent_id: int
):

    left = db.query(
        Task
    ).filter(
        Task.parent_id == parent_id,
        Task.status != "completed"
    ).count()

    if left == 0:

        parent = db.query(
            Task
        ).filter(
            Task.id == parent_id
        ).first()

        if parent:

            parent.status = "completed"

            parent.completed_at = datetime.now()

            db.commit()


def update_overdue_tasks(
    db: Session
):

    tasks = db.query(
        models.Task
    ).filter(
        models.Task.status != "completed"
    ).all()

    for task in tasks:

        if (
            task.deadline and
            task.deadline < datetime.now()
        ):

            task.status = "overdue"

    db.commit()