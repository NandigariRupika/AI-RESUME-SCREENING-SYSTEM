import fitz


def extract_text_from_pdf(pdf_file):

    text = ""

    document = fitz.open(pdf_file.path)

    for page in document:
        text += page.get_text()

    document.close()

    return text