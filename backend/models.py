from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    email = Column(String(150), unique=True, nullable=False)
    password = Column(String(255), nullable=False)

    role = Column(
        Enum("manager", "employee"),
        default="employee"
    )

    full_name = Column(String(150))
    department = Column(String(150))

    created_at = Column(
        DateTime,
        server_default=func.now()
    )


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)

    title = Column(String(150), nullable=False)
    description = Column(Text)

    priority = Column(
        Enum("low", "medium", "high"),
        default="medium"
    )

    status = Column(
        Enum(
            "planned",
            "in_progress",
            "completed",
            "overdue"
        ),
        default="planned"
    )

    deadline = Column(DateTime)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    completed_at = Column(DateTime)

    creator_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    assignee_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    assignee = relationship(
        "User",
        foreign_keys=[assignee_id]
    )

    parent_id = Column(
        Integer,
        ForeignKey("tasks.id"),
        nullable=True
    )