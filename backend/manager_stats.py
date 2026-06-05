from sqlalchemy import func
from models import Task

def employee_report(db):

    return db.query(

        Task.assignee_id,

        func.count(Task.id),

        func.sum(
            Task.status == "completed"
        )

    ).group_by(
        Task.assignee_id
    ).all()