from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Integer,
    String,
)

from app.core.database import Base


class UserResponse(Base):

    __tablename__ = "user_responses"

    id = Column(Integer, primary_key=True)

    phone_number = Column(String(20))

    question_id = Column(Integer)

    user_answer = Column(String(5))

    is_correct = Column(Boolean)

    answered_at = Column(
        DateTime,
        default=datetime.utcnow,
    )