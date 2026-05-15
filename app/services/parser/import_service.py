# app/services/parser/import_service.py

from app.services.ai.gemini_service import GeminiService
from app.services.database.question_service import QuestionService
from app.core.logger import logger


class ImportService:

    def __init__(self, db):
        self.db = db
        self.gemini_service = GeminiService()
        self.question_service = QuestionService(db)

    def import_questions(
        self,
        text: str,
    ):

        questions = self.gemini_service.extract_questions(
            text
        )

        saved_count = 0
        skipped_images = 0

        for q in questions:

            try:

                # -----------------------------
                # Skip image-based questions
                # -----------------------------
                if q.get("has_image") is True:

                    skipped_images += 1

                    logger.warning(
                        f"Skipping image question: "
                        f"{q.get('question_number')}"
                    )

                    continue

                # -----------------------------
                # NAT handling
                # -----------------------------
                if q.get("question_type") == "NAT":

                    q["option_a"] = None
                    q["option_b"] = None
                    q["option_c"] = None
                    q["option_d"] = None

                # -----------------------------
                # Save to DB
                # -----------------------------
                self.question_service.create_question(
                    q
                )

                saved_count += 1

            except Exception as error:

                logger.error(
                    f"Failed to save question "
                    f"{q.get('question_number')}: "
                    f"{error}"
                )

        logger.info(
            f"Saved {saved_count} questions"
        )

        logger.info(
            f"Skipped {skipped_images} image questions"
        )

        return {
            "saved_questions": saved_count,
            "skipped_image_questions": skipped_images,
        }