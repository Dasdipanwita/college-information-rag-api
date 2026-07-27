from pypdf import PdfReader
import fitz
import pytesseract
from PIL import Image
import io


# Tesseract executable location
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text_from_pdf(file):
    # Read PDF bytes once
    pdf_bytes = file.read()

    # -------------------------
    # 1. Try normal extraction
    # -------------------------
    reader = PdfReader(io.BytesIO(pdf_bytes))

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    # If enough text was extracted, OCR is unnecessary
    if len(text.strip()) > 50:
        print("Normal PDF detected - using PyPDF")
        return text.strip()

    # -------------------------
    # 2. OCR fallback
    # -------------------------
    print("Scanned PDF detected - using OCR")

    document = fitz.open(stream=pdf_bytes, filetype="pdf")

    ocr_text = ""

    for page_number in range(len(document)):
        page = document.load_page(page_number)

        # Render page at higher resolution for OCR
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

        image = Image.open(
            io.BytesIO(pix.tobytes("png"))
        )

        page_text = pytesseract.image_to_string(
            image,
            lang="eng"
        )

        ocr_text += page_text + "\n"

    document.close()

    return ocr_text.strip()