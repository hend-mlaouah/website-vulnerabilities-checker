from serpapi import GoogleSearch
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import re

API_KEY = "5b6c28cf4df23748820506cf4404980d890b08bf1ad8a34aa1040a0677e6f235"  

visited = set()
all_links = set()
file_links = set()

def is_file_url(url):
    file_extensions = (
        ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
        ".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp",
        ".zip", ".rar", ".7z", ".tar", ".gz", ".txt", ".csv", ".xml", ".json", ".mp3", ".mp4"
    )
    return any(url.lower().endswith(ext) for ext in file_extensions)

def extract_links_from_page(url):
    try:
        response = requests.get(url, timeout=5)
        if "text/html" not in response.headers.get("Content-Type", ""):
            return  # Ce n'est pas une page HTML

        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup.find_all("a", href=True):
            full_url = urljoin(url, tag["href"])
            if full_url not in visited:
                visited.add(full_url)
                all_links.add(full_url)
                if is_file_url(full_url):
                    file_links.add(full_url)
    except Exception as e:
        print(f"Erreur en explorant {url} : {e}")

def google_dork_crawl(domain):
    print(f"[+] Recherche Google Dork : site:{domain}")
    search = GoogleSearch({
        "engine": "google",
        "q": f"site:{domain}",
        "api_key": API_KEY,
        "num": 20
    })
    results = search.get_dict()
    urls = []

    if "organic_results" in results:
        for result in results["organic_results"]:
            url = result.get("link")
            if url:
                urls.append(url)
    return urls

if __name__ == "__main__":
    domain_input = input("Entrez le domaine du site web : ").strip()
    starting_urls = google_dork_crawl(domain_input)

    print(f"[+] {len(starting_urls)} pages trouvées via Google")
    for url in starting_urls:
        extract_links_from_page(url)

    print("\n=== Liens trouvés ===")
    for link in sorted(all_links):
        print(link)

    print("\n=== Fichiers/documents détectés ===")
    for doc in sorted(file_links):
        print(doc)
