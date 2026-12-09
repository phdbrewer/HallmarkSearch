from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)

from hallmark_config.settings import *
from pypdf import PdfReader, PdfWriter


def main():

    if len(sys.argv) != 5:

        print(
            "\nUsage:\n"
            "python extract_pdf_pages.py "
            "input.pdf "
            "start_page "
            "end_page "
            "output.pdf\n"
        )

        return

    input_pdf = Path(sys.argv[1])

    start_page = int(sys.argv[2])

    end_page = int(sys.argv[3])

    output_pdf = Path(sys.argv[4])

    reader = PdfReader(input_pdf)

    writer = PdfWriter()

    for page_num in range(
        start_page - 1,
        end_page
    ):
        writer.add_page(
            reader.pages[page_num]
        )

    output_pdf.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output_pdf,
        "wb"
    ) as f:

        writer.write(f)

    print(
        f"Created: {output_pdf}"
    )


if __name__ == "__main__":
    main()