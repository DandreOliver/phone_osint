from modules.formatter import generate_formats
from modules.dorker import build_dorks
from modules.search import run_search
from modules.parser import extract_entities
from modules.graph import build_graph

import json
import os

os.makedirs("output", exist_ok=True)

number = input("Enter phone number: ")

formats = generate_formats(number)
dorks = build_dorks(formats)

all_results = []

print("\n[+] Running searches...\n")

for d in dorks:
    print(f"[DORK] {d}")
    results = run_search(d)
    for r in results:
        entities = extract_entities(r)
        all_results.append({
            "query": d,
            "text": r,
            "entities": entities
        })

with open("output/results.json", "w") as f:
    json.dump(all_results, f, indent=2)

build_graph(number, all_results)

print("\n[+] Done. Check output/")
