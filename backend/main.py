from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import datetime

import security
import models
import schemas
import crud
import stats

from database import SessionLocal, engine
from auth import router as auth_router



app = FastAPI(title="Task Planner")
app.include_router(auth_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/tasks")
def add_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):

    user = db.query(models.User)\
        .filter(models.User.id == user_id)\
        .first()

    if user.role != "manager":
        raise HTTPException(
            status_code=403,
            detail="Only manager can create tasks"
        )

    return crud.create_task(
        db,
        task,
        user_id
    )
@app.get("/tasks")
def get_tasks(
    db: Session = Depends(get_db)
):

    crud.update_overdue_tasks(db)

    return db.query(
        models.Task
    ).all()

@app.post("/tasks/{task_id}/complete")
def complete(task_id: int, db: Session = Depends(get_db)):
    crud.complete_task(db, task_id)
    return {"status": "completed"}

@app.get("/stats")
def get_stats(
    db: Session = Depends(get_db)
):

    crud.update_overdue_tasks(db)

    return stats.productivity(
        db,
        user_id=1
    )

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/employees")
def get_employees(
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):

    manager = db.query(models.User)\
        .filter(models.User.id == user_id)\
        .first()

    if manager.role != "manager":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    return db.query(models.User)\
        .filter(models.User.role == "employee")\
        .all()

@app.get("/manager/statistics")
def manager_statistics(
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):

    manager = db.query(models.User)\
        .filter(models.User.id == user_id)\
        .first()

    if manager.role != "manager":
        raise HTTPException(
            403,
            "Access denied"
        )

    result = []

    employees = db.query(models.User)\
        .filter(models.User.role == "employee")\
        .all()

    for emp in employees:

        total = db.query(models.Task)\
            .filter(
                models.Task.assignee_id == emp.id
            ).count()

        completed = db.query(models.Task)\
            .filter(
                models.Task.assignee_id == emp.id,
                models.Task.status == "completed"
            ).count()

        efficiency = 0

        if total > 0:
            efficiency = round(
                completed / total * 100,
                 2
            )

        result.append({
            "employee": emp.full_name,
            "total_tasks": total,
            "completed_tasks": completed,
            "efficiency": efficiency
        })
    
    return result

@app.get("/manager/overdue")
def overdue_tasks(
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):

    return db.query(models.Task)\
        .filter(
            models.Task.deadline < datetime.now(),
            models.Task.status != "completed"
        ).all()

@app.get("/manager/workload")
def workload(
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):

    manager = db.query(models.User)\
        .filter(models.User.id == user_id)\
        .first()

    if manager.role != "manager":
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    employees = db.query(models.User)\
        .filter(models.User.role == "employee")\
        .all()

    result = []

    for emp in employees:

        active_tasks = db.query(models.Task)\
            .filter(
                models.Task.assignee_id == emp.id,
                models.Task.status != "completed"
            )\
            .count()

        result.append({
            "employee": emp.full_name,
            "active_tasks": active_tasks
        })

    return result

@app.get("/manager/tasks")
def manager_tasks(
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):

    tasks = db.query(
        models.Task
    ).all()

    result = []

    for task in tasks:

        employee = db.query(
            models.User
        ).filter(
            models.User.id ==
            task.assignee_id
        ).first()

        result.append({

            "id": task.id,

            "title": task.title,

            "status": task.status,

            "employee":
                employee.full_name
                if employee
                else None
        })

    return result