import requests
from pathlib import Path
from urllib.parse import urljoin, urlparse 
from bs4 import BeautifulSoup 

RAW_DIR = Path("data/raw_pdfs")
RAW_DIR.mkdir(parents=True, exist_ok=True)

def fetch_pdf_from_url(url):
    """
    Given a URL (PDF or webpage), tries to return a local PDF file.
    """
    if url.lower().endswith(".pdf"):
        # Direct PDF link, just download
        return download_pdf(url)

    # Otherwise, try to scrape PDF link from HTML page
    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
    except Exception as e:
        raise ValueError(f"Failed to fetch URL: {e}")

    soup = BeautifulSoup(resp.text, "html.parser")
    pdf_link = None

    # Look for links ending with .pdf
    for a in soup.find_all("a", href=True):
        if a['href'].lower().endswith(".pdf"):
            pdf_link = urljoin(url, a['href'])
            break

    if not pdf_link:
        raise ValueError("No PDF found on the page.")

    return download_pdf(pdf_link)

def download_pdf(url):
    name = Path(urlparse(url).path).name
    out = RAW_DIR / name

    if out.exists():
        return out

    r = requests.get(url, timeout=30)
    r.raise_for_status()

    with open(out, "wb") as f:
        f.write(r.content)

    return out
