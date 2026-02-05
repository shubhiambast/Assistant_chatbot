import fitz
import re
from pathlib import Path

PARSED_DIR = Path("data/parsed_text")
PARSED_DIR.mkdir(parents=True, exist_ok=True)

SECTIONS = [
    "abstract","introduction","preliminaries",
    "methods","materials and methods","experiment",
    "results","discussion","conclusion"
]

def normalize(text):
    return re.sub(r"\s+", " ", text.lower())

def extract_sections(text):
    sections = {}
    text = normalize(text)

    for i, s in enumerate(SECTIONS):
        pattern = rf"{s}(.*?)(?={SECTIONS[i+1] if i+1 < len(SECTIONS) else '$'})"
        match = re.search(pattern, text)
        if match:
            sections[s] = match.group(1)
    return sections

def parse_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = "".join(p.get_text() for p in doc)
    sections = extract_sections(text)

    for sec, content in sections.items():
        out = PARSED_DIR / f"{pdf_path.stem}__{sec}.txt"
        out.write_text(content)
