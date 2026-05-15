from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Integer,
    JSON,
    String,
)

from app.core.database import Base


class QuizSession(Base):

    __tablename__ = "quiz_sessions"

    id = Column(Integer, primary_key=True)

    phone_number = Column(String(20))

    session_id = Column(String(100))

    question_ids = Column(JSON)

    current_question_index = Column(
        Integer,
        default=0,
    )

    score = Column(
        Integer,
        default=0,
    )

    status = Column(
        String(20),
        default="ACTIVE",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )