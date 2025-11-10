import sys
import requests
import colorama
from colorama import Fore, init
from urllib.parse import urlparse

init(autoreset=True)

def is_valid_url(url):
    try:
        parsed = urlparse(url)
        return parsed.scheme in ("http", "https") and parsed.netloc
    except:
        return False

if len(sys.argv) == 2:
    url = sys.argv[1]

    if not is_valid_url(url):
        print(Fore.RED + "Invalid URL. It must begin with http:// or https:// and be well-formed.")
        sys.exit(1)

    print(Fore.BLUE + "\nChecking Security Headers...\n")

    try:
        x = requests.get(url, timeout=10)
        headers = x.headers


        if headers.get('X-XSS-Protection', None) is None:
            print(Fore.RED + "X-XSS-Protection is Missing\n")
        else:
            print(Fore.GREEN + "X-XSS-Protection is Present\n")

        if headers.get('X-Content-Type-Options', None) is None:
            print(Fore.RED + "X-Content-Type-Options is Missing\n")
        else:
            print(Fore.GREEN + "X-Content-Type-Options is Present\n")

        if headers.get('Strict-Transport-Security', None) is None:
            print(Fore.RED + "Strict-Transport-Security is Missing\n")
        else:
            print(Fore.GREEN + "Strict-Transport-Security is Present\n")

        if headers.get('Content-Security-Policy', None) is None:
            print(Fore.RED + "Content-Security-Policy is Missing\n")
        else:
            print(Fore.GREEN + "Content-Security-Policy is Present\n")

    except requests.exceptions.RequestException as e:
        print(Fore.RED + f"An error occurred during the request: {e}")

else:
    sys.stderr.write(f"Use: python {sys.argv[0]} <url>\n")
