import re

from app.core.logger import logger


class AnswerKeyParser:

    @staticmethod
    def extract_answers(
        text: str,
    ):

        answer_map = {}

        try:

            # -----------------------------------
            # CLEAN TEXT
            # -----------------------------------
            cleaned_text = text

            cleaned_text = cleaned_text.replace(
                "\n",
                " "
            )

            cleaned_text = re.sub(
                r'\s+',
                ' ',
                cleaned_text
            )

            # -----------------------------------
            # STRICT ANSWER KEY REGEX
            # -----------------------------------
            pattern = re.compile(

                r'(\d+)'                  # Question number
                r'\s+'
                r'(MCQ|MSQ|NAT)'          # Type
                r'\s+'
                r'([A-Z]{2,5})'           # Subject code
                r'\s+'
                r'([A-D](?:,[A-D])*)',    # Answer

                re.IGNORECASE
            )

            matches = pattern.findall(
                cleaned_text
            )

            logger.info(
                f"Raw answer matches found: {len(matches)}"
            )

            for match in matches:

                q_no = match[0].strip()

                q_type = match[1].strip()

                subject = match[2].strip()

                answer = match[3].strip()

                answer_map[q_no] = answer

            logger.info(
                f"Extracted {len(answer_map)} answers"
            )

            # -----------------------------------
            # DEBUG MISSING QUESTIONS
            # -----------------------------------
            expected = set(
                str(i) for i in range(1, 56)
            )

            found = set(
                answer_map.keys()
            )

            missing = expected - found

            if missing:

                logger.warning(
                    f"Missing answers for: "
                    f"{sorted(missing)}"
                )

        except Exception as error:

            logger.error(
                f"Answer extraction failed: "
                f"{error}"
            )

        return answer_map