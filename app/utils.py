import pdf2image
from pypdf import PdfReader

def pdf_to_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def render_pdf_preview(pdf_path):
    images = pdf2image.convert_from_path(pdf_path, first_page=1, last_page=1)
    return images[0]  # PIL Image object
