from pathlib import Path
import shutil

CACHE_FILE = Path("data/current_url.txt")

DATA_DIRS = [
    Path("data/raw_pdfs"),
    Path("data/parsed_text"),
    Path("data/vectorstore"),
]

def reset_workspace():
    for d in DATA_DIRS:
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True, exist_ok=True)
        
def is_new_paper(url: str) -> bool:
    if not CACHE_FILE.exists():
        CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
        CACHE_FILE.write_text(url)
        return True

    old_url = CACHE_FILE.read_text().strip()

    if old_url != url:
        CACHE_FILE.write_text(url)
        return True

    return False 