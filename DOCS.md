# Phone OSINT Pro – Developer Guide

**Version:** 2.0.0-pro  
**Audience:** Developers, Red/Blue team practitioners, OSINT researchers

---

## 1. Architecture Overview

Phone OSINT Pro is a **modular pipeline** designed to take a single “seed” identifier (phone number) and map out potential public exposure nodes.  
It is **fully modular**, allowing you to expand individual modules without touching others.


+----------------+
| main.py | <-- Orchestrates the pipeline
+----------------+
|
v
+----------------+ +----------------+
| formatter.py | ---> | search.py |
| - generates | | - queries |
| multiple | | platforms |
| phone formats| +----------------+
+----------------+
|
v
+----------------+ +----------------+
| parser.py | ---> | dorker.py |
| - cleans raw | | - generates |
| search data | | advanced |
| - structures | | search queries|
+----------------+ +----------------+
|
v
+----------------+
| graph.py |
| - builds node |
| graphs |
| - visualizes |
+----------------+
|
v
+----------------+
| output/ |
| - CSV, JSON |
| - Graph images |
+----------------+


---

## 2. Module Responsibilities

### **main.py**
- Entry point for the CLI  
- Handles user input (number, country code, options)  
- Calls each module in sequence  
- Writes final structured outputs to `output/`

### **formatter.py**
- Normalizes phone number into multiple formats:
  - Local (e.g., `060 584 3334`)  
  - E164 (e.g., `+27605843334`)  
  - International without plus (e.g., `27605843334`)  
- Prepares a **list of variants** for searching

### **search.py**
- Queries public sources for each phone format:
  - Social media (Facebook, LinkedIn, Twitter, Instagram)  
  - Messaging platforms (Telegram, Signal, WhatsApp)  
  - Web mentions (paste sites, forums)  
- Returns **raw search results** to parser

### **parser.py**
- Takes raw search results and extracts:
  - URLs  
  - Names (if available in public context)  
  - Mentions of the number in forums, docs, etc.  
- Structures results into **records for reporting**

### **dorker.py**
- Builds advanced OSINT search queries (“dorks”) for deeper discovery  
- Handles:
  - Platform-specific formats  
  - Localized patterns for South Africa (or other countries)  
- Works alongside search.py for additional coverage

### **graph.py**
- Builds **network graphs** of discovered nodes:  
  - Phone → emails → profiles → mentions  
- Uses `networkx` or `pyvis` to create visualizations  
- Saves graphs as **PNG/HTML** in `output/`

---

## 3. Example Output

**Raw output (JSON):**
```json
{
  "phone": "+27605843334",
  "profiles": {
    "facebook": [],
    "twitter": [],
    "linkedin": [],
    "telegram": []
  },
  "mentions": [
    "https://pastebin.com/xxxx",
    "https://forum.example.com/thread/12345"
  ],
  "graph": "output/graph_27605843334.html"
}

Graph visualization:

[+27605843334] → [Telegram Profile] → [Username]
               → [LinkedIn] → [Company]
               → [Mentions] → [Pastebin Post]
4. Workflow Example
main.py receives phone +27605843334
formatter.py generates:
060 584 3334
+27605843334
27605843334
search.py queries all formats across platforms
parser.py structures the search results
dorker.py generates advanced search queries and feeds them to search.py
graph.py visualizes nodes and connections
output/ contains final reports in JSON/CSV + graph visuals
5. Developer Notes
Extensibility: Add new search modules (e.g., TikTok, Snapchat) without touching the main pipeline
Localization: Easily swap country formats and platform-specific dorks
Security: No unauthorized access or scraping; tool is intended for OSINT only
Versioning: Increment 2.0.0-pro for major enhancements, 2.x.x for minor improvements
6. Dependencies
Python 3.14+
requests
beautifulsoup4
networkx
pyvis (optional, for interactive graph)
pandas (for CSV/JSON output)

Install with:

pip install -r requirements.txt
7. Recommended Enhancements
API integration for platforms allowing legal queries
Multi-threaded search for speed
More advanced graph analytics (centrality, clustering, exposure risk)
Interactive web UI for visual exploration
8. Disclaimer

This tool is strictly for legal OSINT research, authorized red/blue team exercises, and learning purposes.
Do not use it to target real individuals without consent.
All outputs are based on publicly available information.
