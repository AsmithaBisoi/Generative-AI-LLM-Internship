import ssl
import certifi
import re
import time
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = BASE_DIR / "documents"
DOCUMENTS_DIR.mkdir(exist_ok=True)

# SSL certificate configuration
SSL_CONTEXT = ssl.create_default_context(
    cafile=certifi.where()
)

TARGET_COUNT = 50

SEARCH_QUERY = (
    'all:"retrieval augmented generation" OR '
    'all:"large language models" OR '
    'all:"natural language processing" OR '
    'all:"generative artificial intelligence"'
)

API_URL = "https://export.arxiv.org/api/query"


# 1. Search for research papers
def get_research_papers():

    print("Searching arXiv for relevant research papers...")

    parameters = urllib.parse.urlencode({
        "search_query": SEARCH_QUERY,
        "start": 0,
        "max_results": 100,
        "sortBy": "relevance",
        "sortOrder": "descending"
    })

    request = urllib.request.Request(
        f"{API_URL}?{parameters}",
        headers={
            "User-Agent": "RAGKnowledgeBaseStudentProject/1.0"
        }
    )

    with urllib.request.urlopen(
        request,
        timeout=60,
        context=SSL_CONTEXT
    ) as response:

        xml_data = response.read()

    root = ET.fromstring(xml_data)

    namespace = {
        "atom": "http://www.w3.org/2005/Atom"
    }

    papers = []

    for entry in root.findall("atom:entry", namespace):

        paper_id = entry.findtext(
            "atom:id",
            namespaces=namespace
        )

        title = entry.findtext(
            "atom:title",
            namespaces=namespace
        )

        if not paper_id or not title:
            continue

        arxiv_id = paper_id.rstrip("/").split("/")[-1]
        clean_title = " ".join(title.split())

        papers.append((arxiv_id, clean_title))

    return papers


# 2. Download research paper PDFs
def download_pdf(arxiv_id, title):

    safe_title = re.sub(
        r"[^a-zA-Z0-9_-]",
        "_",
        title
    )

    safe_title = safe_title[:75].strip("_")

    filename = (
        f"arxiv_{arxiv_id.replace('/', '_')}_"
        f"{safe_title}.pdf"
    )

    file_path = DOCUMENTS_DIR / filename

    if file_path.exists() and file_path.stat().st_size > 0:
        print(f"Already downloaded: {filename}")
        return True

    pdf_url = f"https://arxiv.org/pdf/{arxiv_id}"

    request = urllib.request.Request(
        pdf_url,
        headers={
            "User-Agent": "RAGKnowledgeBaseStudentProject/1.0"
        }
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=90,
            context=SSL_CONTEXT
        ) as response:

            pdf_data = response.read()

        if not pdf_data.startswith(b"%PDF"):
            print(f"Skipped (not a valid PDF): {title}")
            return False

        file_path.write_bytes(pdf_data)

        print(f"Downloaded: {filename}")

        return True

    except Exception as error:

        print(f"Failed: {title} - {error}")

        return False


# 3. Main program
def main():

    papers = get_research_papers()

    print(f"Found {len(papers)} research papers.")

    successful = 0

    for arxiv_id, title in papers:

        if successful >= TARGET_COUNT:
            break

        if download_pdf(arxiv_id, title):
            successful += 1

        time.sleep(3)

    print("\nDownload process finished.")

    print(
        f"Successfully available from search: {successful}"
    )

    pdf_files = list(DOCUMENTS_DIR.glob("*.pdf"))

    print(
        f"Total PDF files in documents folder: {len(pdf_files)}"
    )


if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        print(
            f"\nDownload process could not finish: {error}"
        )