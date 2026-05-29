from sqlalchemy.orm import Session
from models import Task
import models
from datetime import datetime
import schemas
import security

def create_task(db: Session, task, user_id: int):
    new_task = Task(
        title=task.title,
        description=task.description,
        deadline=task.deadline,
        priority=task.priority,
        user_id=user_id
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    if task.priority == "high":
        create_subtasks(db, new_task)

    return new_task

def create_user(db: Session, user: schemas.UserCreate):
    hashed = security.get_password_hash(user.password)
    db_user = models.User(email=user.email, password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_subtasks(db: Session, parent_task: Task):
    parts = ["Планування", "Реалізація", "Тестування"]

    for p in parts:
        sub = Task(
            title=p,
            parent_id=parent_task.id,
            user_id=parent_task.user_id,
            deadline=parent_task.deadline
        )
        db.add(sub)
    db.commit()

def complete_task(db: Session, task_id: int):
    task = db.query(Task).get(task_id)
    task.status = "completed"
    task.completed_at = datetime.now()
    db.commit()

    if task.parent_id:
        check_parent(db, task.parent_id)

def check_parent(db: Session, parent_id: int):
    left = db.query(Task).filter(
        Task.parent_id == parent_id,
        Task.status != "completed"
    ).count()

    if left == 0:
        parent = db.query(Task).get(parent_id)
        parent.status = "completed"
        parent.completed_at = datetime.now()
        db.commit()
