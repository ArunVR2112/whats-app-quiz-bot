"""
Database models for WhatsApp Quiz Bot
"""
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Boolean, Text, DateTime, JSON, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from typing import Optional

Base = declarative_base()


class StudentPreference(Base):
    """Store student exam preferences"""
    __tablename__ = "student_preferences"
    
    id = Column(Integer, primary_key=True)
    phone_number = Column(String(15), unique=True, nullable=False)
    exam_type = Column(String(50), nullable=False)  # GATE, JEE, UPSC, NEET
    subject = Column(String(100), nullable=False)
    difficulty_level = Column(String(20), nullable=False)  # EASY, MEDIUM, HARD
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (
        Index('idx_phone_number', 'phone_number'),
    )

class Question(Base):

    __tablename__ = "questions"

    id = Column(
        Integer,
        primary_key=True
)

    question_number = Column(
        String(20),
        nullable=True,
        index=True
    )

    exam_type = Column(
        String(50),
        nullable=False,
        index=True
    )

    subject = Column(
        String(100),
        nullable=False,
        index=True
    )

    paper_code = Column(
        String(20),
        nullable=True
    )

    section = Column(
        String(100),
        nullable=True
    )

    difficulty_level = Column(
        String(20),
        nullable=True,
        index=True
    )

    topic = Column(
        String(100),
        nullable=True
    )

    question_type = Column(
        String(20),
        default="MCQ"
    )

    question_text = Column(
        Text,
        nullable=False
    )

    option_a = Column(
        Text,
        nullable=True
    )

    option_b = Column(
        Text,
        nullable=True
    )

    option_c = Column(
        Text,
        nullable=True
    )

    option_d = Column(
        Text,
        nullable=True
    )

    correct_answer = Column(
        String(10),
        nullable=True
    )

    has_image = Column(
        Boolean,
        default=False
    )

    source = Column(
        String(50),
        nullable=True
    )

    year = Column(
        Integer,
        nullable=True
    )

    organizing_institute = Column(
        String(200),
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    __table_args__ = (
        Index(
            'idx_exam_subject_difficulty',
            'exam_type',
            'subject',
            'difficulty_level'
        ),
    )

class QuizSession(Base):
    """Track active quiz sessions"""
    __tablename__ = "quiz_sessions"
    
    id = Column(Integer, primary_key=True)
    phone_number = Column(String(15), nullable=False, index=True)
    session_id = Column(String(100), unique=True, nullable=False, index=True)
    question_ids = Column(JSON, nullable=False)  # List of question IDs: [1, 2, 3, ...]
    current_question_index = Column(Integer, default=0)
    score = Column(Integer, default=0)
    status = Column(String(20), default="ACTIVE")  # ACTIVE, COMPLETED
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    
    __table_args__ = (
        Index('idx_phone_session', 'phone_number', 'status'),
    )


class UserResponse(Base):
    """Store user quiz responses"""
    __tablename__ = "user_responses"
    
    id = Column(Integer, primary_key=True)
    phone_number = Column(String(15), nullable=False, index=True)
    question_id = Column(Integer, nullable=False)
    user_answer = Column(String(1), nullable=False)  # A, B, C, or D
    is_correct = Column(Boolean, default=False)
    response_time = Column(Integer, nullable=True)  # in seconds
    answered_at = Column(DateTime, default=datetime.utcnow, index=True)


class ConversationState(Base):
    """Track conversation state for multi-turn interactions"""
    __tablename__ = "conversation_states"
    
    id = Column(Integer, primary_key=True)
    phone_number = Column(String(15), unique=True, nullable=False, index=True)
    session_id = Column(String(100), nullable=True)
    current_state = Column(String(50), default="IDLE")  # IDLE, WAITING_FOR_ANSWER, QUIZ_COMPLETED
    last_message_time = Column(DateTime, default=datetime.utcnow)
    meta_data  = Column(JSON, nullable=True)  # Extra data like quiz attempts, preferences, etc.


# Database connection setup
DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/quizbot_db"

engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Create all tables"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency for getting database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
