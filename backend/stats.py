from sqlalchemy.orm import Session
from sqlalchemy import func

from models import Task


def productivity(
    db: Session,
    user_id: int
):

    avg = db.query(
        func.avg(
            func.timestampdiff(
                func.HOUR,
                Task.created_at,
                Task.completed_at
            )
        )
    ).filter(
        Task.status == "completed"
    ).scalar()

    best = db.query(
        func.dayname(Task.completed_at),
        func.count()
    ).group_by(
        func.dayname(Task.completed_at)
    ).order_by(
        func.count().desc()
    ).first()

    return {
        "avg_hours": avg,
        "best_day": best[0] if best else None
    }