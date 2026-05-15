# app/models/question.py

from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Boolean
from sqlalchemy import DateTime

from app.core.database import Base


class Question(Base):

    __tablename__ = "questions"

    __table_args__ = {
        "extend_existing": True
    }

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    question_number = Column(
        String(20),
        nullable=True
    )

    exam_type = Column(
        String(50),
        nullable=True
    )

    subject = Column(
        String(100),
        nullable=True
    )

    question_text = Column(
        Text,
        nullable=False
    )

    option_a = Column(Text)

    option_b = Column(Text)

    option_c = Column(Text)

    option_d = Column(Text)

    correct_answer = Column(
        String(20),
        nullable=True
    )

    question_type = Column(
        String(20),
        default="MCQ"
    )

    has_image = Column(
        Boolean,
        default=False
    )

    image_path = Column(
        Text,
        nullable=True
    )

    year = Column(
        Integer,
        nullable=True
    )

    source = Column(
        String(100),
        default="PDF_IMPORT"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )