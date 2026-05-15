from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Integer,
    JSON,
    String,
)

from app.core.database import Base


class ConversationState(Base):

    __tablename__ = "conversation_states"

    id = Column(Integer, primary_key=True)

    phone_number = Column(
        String(20),
        unique=True,
    )

    current_state = Column(
        String(50),
        default="IDLE",
    )

    meta_data = Column(JSON)

    last_message_time = Column(
        DateTime,
        default=datetime.utcnow,
    )