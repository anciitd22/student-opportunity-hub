import json
import re
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
HEADERS = {"User-Agent": "StudentOpportunityHub/1.0"}


def read_catalog():
    return json.loads((ROOT / "data" / "source_catalog.json").read_text(encoding="utf-8"))


def fetch_html(url: str) -> dict:
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    title = soup.title.get_text(" ", strip=True) if soup.title else url
    body = soup.get_text(" ", strip=True)
    return {"url": url, "title": title, "summary": body[:800]}


def extract_pdf_summary(url: str) -> dict:
    response = requests.get(url, headers=HEADERS, timeout=60)
    response.raise_for_status()
    target = ROOT / "data" / "_last_pdf.pdf"
    target.write_bytes(response.content)

    reader = PdfReader(str(target))
    text = " ".join((page.extract_text() or "") for page in reader.pages[:3])
    summary = re.sub(r"\s+", " ", text).strip()[:1200]
    return {"pdf_url": url, "pdf_summary": summary}


def main():
    outputs = []
    for source in read_catalog():
        try:
            result = fetch_html(source["base_url"])
            if source.get("sample_pdf"):
                result.update(extract_pdf_summary(source["sample_pdf"]))
            outputs.append(result)
        except Exception as exc:
            outputs.append({"url": source["base_url"], "error": str(exc)})

    out_path = ROOT / "data" / "fetched_sources.json"
    out_path.write_text(json.dumps(outputs, indent=2), encoding="utf-8")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
