import os

import fitz


class PDFImageExtractor:

    def __init__(
        self,
        pdf_path,
        output_dir="images",
    ):

        self.pdf_path = pdf_path

        self.output_dir = output_dir

        os.makedirs(
            output_dir,
            exist_ok=True,
        )

    def extract_images(self):

        document = fitz.open(
            self.pdf_path,
        )

        image_paths = []

        for page_index in range(len(document)):

            page = document[page_index]

            images = page.get_images(
                full=True,
            )

            for image_index, image in enumerate(images):

                xref = image[0]

                base_image = (
                    document.extract_image(xref)
                )

                image_bytes = (
                    base_image["image"]
                )

                image_ext = (
                    base_image["ext"]
                )

                image_name = (
                    f"page_{page_index+1}_{image_index}.{image_ext}"
                )

                image_path = os.path.join(
                    self.output_dir,
                    image_name,
                )

                with open(
                    image_path,
                    "wb",
                ) as file:

                    file.write(image_bytes)

                image_paths.append(image_path)

        return image_paths