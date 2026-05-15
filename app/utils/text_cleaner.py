import re


class TextCleaner:

    @staticmethod
    def clean(text: str):

        text = text.replace("\\r", "\\n")

        text = re.sub(
            r"Page\\s+\\d+\\s+of\\s+\\d+",
            "",
            text,
            flags=re.IGNORECASE,
        )

        text = re.sub(
            r"[ \\t]+",
            " ",
            text,
        )

        text = re.sub(
            r"\\n+",
            "\\n",
            text,
        )

        return text.strip()
    

