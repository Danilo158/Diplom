from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import SessionLocal, engine
import models, schemas, crud, stats, security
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

# ---------- TASKS ----------

@app.post("/tasks")
def add_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):
    return crud.create_task(db, task, user_id=user_id)

@app.get("/tasks")
def get_tasks(
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):
    return db.query(models.Task).filter(
        models.Task.user_id == user_id
    ).all()

@app.post("/tasks/{task_id}/complete")
def complete(
    task_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):
    crud.complete_task(db, task_id)
    return {"status": "completed"}

# ---------- STATS ----------

@app.get("/stats")
def get_stats(
    db: Session = Depends(get_db),
    user_id: int = Depends(security.verify_token)
):
    return stats.productivity(db, user_id=user_id)

# ---------- ROOT ----------

@app.get("/")
def root():
    return {"status": "ok"}