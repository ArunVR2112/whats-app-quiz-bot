# app/services/database/question_service.py

from sqlalchemy.orm import Session

from app.models.question import Question

from app.core.logger import logger


class QuestionService:

    def __init__(
        self,
        db: Session,
    ):

        self.db = db

    def save_questions(
        self,
        questions: list,
    ):

        saved = 0

        failed = 0

        for q in questions:

            try:

                question = Question(

                    question_number=q.get(
                        "question_number"
                    ),

                    exam_type="GATE",

                    subject="Mechanical Engineering",

                    question_text=q.get(
                        "question_text"
                    ),

                    option_a=q.get(
                        "option_a"
                    ),

                    option_b=q.get(
                        "option_b"
                    ),

                    option_c=q.get(
                        "option_c"
                    ),

                    option_d=q.get(
                        "option_d"
                    ),

                    correct_answer=q.get(
                        "correct_answer"
                    ),

                    question_type=q.get(
                        "question_type"
                    ),

                    has_image=q.get(
                        "has_image"
                    ),

                    image_path=q.get(
                        "image_path"
                    ),
                )

                self.db.add(question)

                saved += 1

            except Exception as error:

                failed += 1

                logger.error(
                    f"Save failed: {error}"
                )

        self.db.commit()

        return {

            "saved": saved,

            "failed": failed,
        }