import re

from dataclasses import dataclass

from typing import Optional
from typing import List
from typing import Dict
from typing import Tuple

from app.core.logger import logger


@dataclass
class ParsedQuestion:

    question_number: Optional[str] = None

    question_text: Optional[str] = None

    option_a: Optional[str] = None

    option_b: Optional[str] = None

    option_c: Optional[str] = None

    option_d: Optional[str] = None

    correct_answer: Optional[str] = None

    exam_type: Optional[str] = "GATE"

    subject: Optional[str] = None

    paper_code: Optional[str] = None

    section: Optional[str] = None

    topic: Optional[str] = None

    question_type: str = "MCQ"

    has_image: bool = False

    image_path: Optional[str] = None

    year: Optional[int] = None

    organizing_institute: Optional[str] = None

    source: str = "PDF_IMPORT"


class MCQParser:

    IMAGE_KEYWORDS = [
        "figure",
        "diagram",
        "graph",
        "shown in the figure",
        "table",
        "plot",
        "schematic",
    ]

    def __init__(self, text: str):

        self.text = text

        self.questions = []

        self.metadata = self.extract_metadata()

    def extract_metadata(self):

        metadata = {

            "exam_type": "GATE",

            "subject": "Mechanical Engineering",

            "paper_code": "ME",

            "year": None,

            "organizing_institute": None,
        }

        year_match = re.search(
            r'20\d{2}',
            self.text,
        )

        if year_match:

            metadata["year"] = int(
                year_match.group()
            )

        return metadata

    def detect_image_question(
        self,
        text: str,
    ):

        text = text.lower()

        return any(
            keyword in text
            for keyword in self.IMAGE_KEYWORDS
        )

    def parse(self) -> List[ParsedQuestion]:

        self.questions = []

        cleaned_text = self.text

        # -----------------------------------------
        # CLEAN COMMON GARBAGE
        # -----------------------------------------
        cleaned_text = re.sub(
            r'Q\.\s*\d+\s*[-–]\s*Q\.\s*\d+\s*carry.*?marks?',
            '',
            cleaned_text,
            flags=re.IGNORECASE
        )

        cleaned_text = re.sub(
            r'END OF THE QUESTION PAPER',
            '',
            cleaned_text,
            flags=re.IGNORECASE
        )

        cleaned_text = re.sub(
            r'GATE\s+\d{4}',
            '',
            cleaned_text,
            flags=re.IGNORECASE
        )

        # -----------------------------------------
        # SPLIT USING QUESTION START
        # -----------------------------------------
        blocks = re.split(
            r'(?=Q\.\s*\d+)',
            cleaned_text
        )

        logger.info(
            f"Found {len(blocks)} raw question blocks"
        )

        seen_questions = set()

        for block in blocks:

            try:

                block = block.strip()

                if not block.startswith("Q."):
                    continue

                # -----------------------------------------
                # QUESTION NUMBER
                # -----------------------------------------
                q_match = re.search(
                    r'Q\.\s*(\d+)',
                    block
                )

                if not q_match:
                    continue

                question_number = q_match.group(1)

                # -----------------------------------------
                # REMOVE DUPLICATES
                # -----------------------------------------
                if question_number in seen_questions:
                    continue

                seen_questions.add(question_number)

                # -----------------------------------------
                # SKIP SMALL/BROKEN BLOCKS
                # -----------------------------------------
                if len(block) < 30:
                    continue

                lower_block = block.lower()

                if (
                    "answer key" in lower_block
                    or "carry one mark" in lower_block
                    or "carry two marks" in lower_block
                ):
                    continue

                # -----------------------------------------
                # MCQ DETECTION
                # -----------------------------------------
                mcq_pattern = re.compile(

                    r'(.*?)'
                    r'\(A\)\s*(.*?)'
                    r'\(B\)\s*(.*?)'
                    r'\(C\)\s*(.*?)'
                    r'\(D\)\s*(.*)',

                    re.DOTALL
                )

                option_match = mcq_pattern.search(block)

                # =====================================================
                # MCQ QUESTION
                # =====================================================
                if option_match:

                    question_text = option_match.group(1)

                    question_text = re.sub(
                        r'Q\.\s*\d+',
                        '',
                        question_text
                    ).strip()

                    option_a = option_match.group(2).strip()
                    option_b = option_match.group(3).strip()
                    option_c = option_match.group(4).strip()
                    option_d = option_match.group(5).strip()

                    # Remove accidental next question
                    option_d = re.split(
                        r'Q\.\s*\d+',
                        option_d
                    )[0].strip()

                    if not all([
                        option_a,
                        option_b,
                        option_c,
                        option_d
                    ]):
                        continue

                    question = ParsedQuestion(

                        question_number=question_number,

                        question_text=question_text,

                        option_a=option_a,
                        option_b=option_b,
                        option_c=option_c,
                        option_d=option_d,

                        question_type="MCQ",

                        has_image=self.detect_image_question(
                            block
                        ),

                        exam_type=self.metadata.get(
                            "exam_type"
                        ),

                        subject=self.metadata.get(
                            "subject"
                        ),

                        paper_code=self.metadata.get(
                            "paper_code"
                        ),

                        year=self.metadata.get(
                            "year"
                        ),
                    )

                    self.questions.append(question)

                # =====================================================
                # NAT QUESTION
                # =====================================================
                else:

                    question_text = re.sub(
                        r'Q\.\s*\d+',
                        '',
                        block
                    ).strip()

                    if len(question_text) < 15:
                        continue

                    question = ParsedQuestion(

                        question_number=question_number,

                        question_text=question_text,

                        question_type="NAT",

                        has_image=self.detect_image_question(
                            block
                        ),

                        exam_type=self.metadata.get(
                            "exam_type"
                        ),

                        subject=self.metadata.get(
                            "subject"
                        ),

                        paper_code=self.metadata.get(
                            "paper_code"
                        ),

                        year=self.metadata.get(
                            "year"
                        ),
                    )

                    self.questions.append(question)

            except Exception as error:

                logger.error(
                    f"Failed parsing block: {error}"
                )

        logger.info(
            f"Total questions parsed: {len(self.questions)}"
        )

        return self.questions