
import re


class RegexUtils:

    @staticmethod
    def extract_question_number(block: str):

        match = re.search(
            r"Q\\.(\\d+)",
            block,
        )

        if match:

            return match.group(1)

        return None