import argparse
import importlib
import json
import os

from . import crawler_check
from . import dns_records
from . import https_checker
from . import ssl_checker

def main():
    parser = argparse.ArgumentParser(
        description="Scanner Web modulaire - analyse des en-têtes HTTP, SSL/TLS, DNS et crawling"
    )

    parser.add_argument("target", help="Domaine ou URL à scanner (ex: example.com ou https://example.com)")
    parser.add_argument("--headers", action="store_true", help="Analyser les en-têtes HTTP")
    parser.add_argument("--ssl", action="store_true", help="Vérifier le certificat SSL/TLS")
    parser.add_argument("--dns", action="store_true", help="Analyser les enregistrements DNS")
    parser.add_argument("--crawl", action="store_true", help="Explorer le site via crawling")
    parser.add_argument("--report", default="report.json", help="Nom du fichier de rapport")
    args = parser.parse_args()

    results = {}

    if args.dns:
        print("\n[+] Vérification DNS en cours...")
        try:
            results["dns"] = dns_records.check_dns(args.target)
        except Exception as e:
            results["dns_error"] = str(e)

    if args.ssl:
        print("\n[+] Vérification SSL/TLS en cours...")
        try:
            ssl_checker_obj = ssl_checker.SSLChecker()
            json_args = {"hosts": [args.target]}
            ssl_data = ssl_checker_obj.show_result(ssl_checker_obj.get_args(json_args=json_args))
            results["ssl"] = ssl_data
        except Exception as e:
            results["ssl_error"] = str(e)

    if args.headers:
        print("\n[+] Analyse des en-têtes HTTP en cours...")
        try:
            # Appelle le script http-headers.py via subprocess pour garder son format
            import subprocess
            output = subprocess.getoutput(f"python modules/https-checker.py {args.target}")
            results["http_headers"] = output
        except Exception as e:
            results["http_headers_error"] = str(e)

    if args.crawl:
        print("\n[+] Crawling en cours...")
        try:
            import subprocess
            output = subprocess.getoutput(f"python modules/crawler-check.py")
            results["crawler"] = output
        except Exception as e:
            results["crawler_error"] = str(e)

    with open(args.report, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)

    print(f"\n✅ Scan terminé. Rapport sauvegardé dans {args.report}")

if __name__ == "__main__":
    main()
