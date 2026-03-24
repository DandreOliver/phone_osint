# Phone OSINT Pro 🕵️‍♂️

**Version:** 2.0.0-pro  
**Description:**  
Phone OSINT Pro is a modular, professional phone number reconnaissance tool designed for legal OSINT research. It helps map public signals attached to a phone number, analyze connections, and visualize potential identity exposure.  

> ⚠️ **Note:** This tool is for lawful OSINT, research, and red/blue team simulations. Do **not** target real individuals without authorization.

---

## Features

- Multi-format phone number support (local, E164, international)  
- Social media and messaging app surface enumeration  
- Advanced search dorks tailored for OSINT  
- Parsing and cleaning search results  
- Graph-based visualization of connections  
- Exportable outputs (CSV, JSON, graphs)  
- Modular architecture for easy expansion

---

## File Structure


phone_osintpro/
├── main.py
├── modules/
│ ├── dorker.py # Generates search dorks for social media, messaging apps, and other platforms
│ ├── formatter.py # Formats phone numbers in multiple styles and handles output saving
│ ├── graph.py # Builds graphs of connections and relationships found during OSINT
│ ├── parser.py # Parses raw search results into structured data
│ └── search.py # Performs multi-platform search queries for the provided phone numbers
├── output/ # Folder where scan outputs (CSV, JSON, graphs) are saved
└── venv/ # Virtual environment with dependencies


---

## How It Works

1. **Input a phone number** in local or international format.  
2. **Formatter module** creates multiple phone number variations for OSINT queries.  
3. **Search module** queries popular platforms, social media, and apps for the number.  
4. **Parser module** cleans and structures search results.  
5. **Dorker module** generates advanced search queries (“dorks”) for deeper OSINT mapping.  
6. **Graph module** visualizes relationships and connections derived from search results.  
7. **Output** is saved in `output/` folder for analysis or reporting.

---

## Usage

Activate the virtual environment:

```bash
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

Run the scan:

python main.py -n "+27605843334" -c "ZA"

Show version:

python main.py --version
Modules Overview
formatter.py
Generates different phone number formats for global and local searches
Saves structured outputs to files (CSV/JSON/graphs)
search.py
Queries social media, apps, and web services for the phone number
Handles batch searching with multiple formats
parser.py
Cleans search results
Structures data into usable records for visualization or reporting
dorker.py
Creates advanced OSINT dorks for platforms like Telegram, WhatsApp, Facebook, LinkedIn, etc.
Supports localization (e.g., South Africa specific formats)
graph.py
Builds graphs of the discovered nodes (phone, email, profiles, mentions)
Prepares visualizations for analysis
main.py
Orchestrates the full pipeline: formatting → search → parsing → dorking → graph → output
CLI-ready and versioned
Recommended Enhancements
Add API connectors for platforms that allow legal queries
Expand dorks for more apps (Telegram, Signal, WhatsApp, etc.)
Enhance graph visualization with interactive tools like pyvis or networkx
Multi-country formatting and local OSINT tailoring
License

MIT License
Use responsibly. Only for authorized OSINT research and testing environments.
