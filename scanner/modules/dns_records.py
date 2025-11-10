import sys
import requests
from colorama import Fore, init
from urllib.parse import urlparse

init(autoreset=True)

def extract_domain(url):
    try:
        parsed = urlparse(url)
        return parsed.netloc if parsed.netloc else url
    except:
        return url

def check_dns(domain):
    domain = extract_domain(domain)
    api_url = f"https://networkcalc.com/api/dns/lookup/{domain}"

    print(Fore.BLUE + f"\nChecking DNS records for: {domain}\n")

    try:
        response = requests.get(api_url, timeout=10)
        if response.status_code != 200:
            print(Fore.RED + f"Error: API responded with status code {response.status_code}")
            return

        data = response.json()

        if not data.get("records"):
            print(Fore.YELLOW + "No DNS record found.")
            return

        # Parcourt chaque type d’enregistrement (A, MX, TXT, etc.)
        for record_type, records in data["records"].items():
            print(Fore.GREEN + f"\nType {record_type}:")
            for record in records:
                print(" -", record)

    except requests.exceptions.RequestException as e:
        print(Fore.RED + f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) == 2:
        check_dns(sys.argv[1])
    else:
        sys.stderr.write(f"Use: python {sys.argv[0]} <domain_or_url>\n")
