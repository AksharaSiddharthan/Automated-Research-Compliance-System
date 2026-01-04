import pdfplumber
import re

def parse_pdf(file_path):
    text = ""
    pages = 0

    with pdfplumber.open(file_path) as pdf:
        pages = len(pdf.pages)
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text.lower() + "\n"

    sections = extract_sections(text)
    references = extract_references(text)

    return {
        "pages": pages,
        "text": text,
        "sections": sections,
        "references": references
    }

def extract_sections(text):
    section_titles = [
        "abstract", "keywords", "introduction",
        "methodology", "results", "discussion",
        "conclusion", "references"
    ]
    found = []
    for title in section_titles:
        if re.search(rf"\b{title}\b", text):
            found.append(title)
    return found

def extract_references(text):
    refs = re.findall(r"\[\d+\].+", text)
    return refs
