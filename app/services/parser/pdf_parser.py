# app/services/parser/pdf_reader.py

import fitz

from app.core.logger import logger


class PDFReader:

    def __init__(
        self,
        pdf_path: str,
    ):

        self.pdf_path = pdf_path

    def extract_text(self):

        full_text = ""

        try:

            pdf = fitz.open(
                self.pdf_path
            )

            for page in pdf:

                text = page.get_text()

                full_text += text + "\n"

            pdf.close()

            logger.info(
                "PDF text extracted"
            )

        except Exception as error:

            logger.error(
                f"PDF extraction failed: {error}"
            )

        return full_text