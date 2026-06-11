from pypdf import PdfReader
from docx import Document
from openpyxl import load_workbook
from pptx import Presentation
from io import BytesIO
import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes

def extract_pdf(file_bytes):
    text =""
    pdf = PdfReader(BytesIO(file_bytes))

    for page in pdf.pages:
        page_text = page.extract_text()
        if page_text and page_text.strip():
            text += page_text + "\n"

    if not text.strip():
        images = convert_from_bytes(file_bytes)
        for image in images:
            text += pytesseract.image_to_string(
                image,
                lang="ara+eng"
                ) + "\n"        
            
    return text

def extract_docx(file_bytes):
    doc=Document(BytesIO(file_bytes))
    return "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
    )    

def extract_excel(file_bytes):
    workbook = load_workbook(
        BytesIO(file_bytes),
        data_only=True
    )
    text=""

    for sheet in workbook.worksheets:
        text += f"\nSheet: {sheet.title}\n"

        for row in sheet.iter_rows(values_only=True):
             text += "".join(
            str(cell)
            for cell in row 
            if cell is not None
        )    

        text +="\n"
    return text

def extract_pptx(file_bytes):
    presentation = Presentation(BytesIO(file_bytes))
    text=""

    for slide in presentation.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"
    return text

def extract_text(file_bytes,file_name):
    if file_name.endswith(".pdf"):
        return extract_pdf(file_bytes)
    elif file_name.endswith(".docx"):
        return extract_docx(file_bytes)
    elif file_name.endswith(".xlsx"):
        return extract_excel(file_bytes)
    elif file_name.endswith(".pptx"):
        return extract_pptx(file_bytes)
    else:
        raise ValueError("Unsupported file type")


