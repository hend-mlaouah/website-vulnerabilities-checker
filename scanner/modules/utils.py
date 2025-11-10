# modules/utils.py
import json

def save_report(data, filename="report.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"[+] Rapport sauvegardé dans {filename}")
