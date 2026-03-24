from cli import get  #!/usr/bin/env python3

"""
phone_osintplus main.py
OSINT Pro variant of phone number reconnaissance tool.

Version: 2.0.0-pro
"""

import argparse
import sys
from modules import dorker, formatter, graph, parser, search

__version__ = "2.0.0-pro"


def run_osint(number: str, country: str = "ZA"):
    """
    Run OSINT pipeline for a phone number.
    """
    print(f"[+] Starting OSINT Pro scan for: {number} ({country})")

    # 1️⃣ Format number in multiple styles
    formatted_numbers = formatter.generate_formats(number, country)
    print(f"[+] Generated {len(formatted_numbers)} formats: {formatted_numbers}")

    # 2️⃣ Search / dorking
    search_results = search.search_all(formatted_numbers)
    print(f"[+] Search completed: {len(search_results)} results")

    # 3️⃣ Parse results
    parsed = parser.parse_search_results(search_results)
    print(f"[+] Parsed {len(parsed)} entries")

    # 4️⃣ Generate dorks for advanced OSINT
    dorks = dorker.create_dorks(formatted_numbers)
    print(f"[+] Generated {len(dorks)} dorks for social media & apps")

    # 5️⃣ Graph the connections
    g = graph.build_graph(parsed)
    print(f"[+] Graph built with {len(g.nodes())} nodes")

    # 6️⃣ Output
    output_file = formatter.save_output(parsed, g, number)
    print(f"[+] Results saved to {output_file}")

    print("[+] OSINT Pro scan completed successfully.")


def main():
    parser_cli = argparse.ArgumentParser(
        description=f"Phone OSINT Pro v{__version__} - Phone number intelligence tool"
    )
    parser_cli.add_argument(
        "-n",
        "--number",
        type=str,
        required=True,
        help="Phone number to scan (E164 / local)",
    )
    parser_cli.add_argument(
        "-c",
        "--country",
        type=str,
        default="ZA",
        help="Country code for formatting (default: ZA)",
    )
    parser_cli.add_argument(
        "-v", "--version", action="store_true", help="Show tool version"
    )

    args = parser_cli.parse_args()

    if args.version:
        print(f"Phone OSINT Pro version {__version__}")
        sys.exit(0)

    run_osint(args.number, args.country)


if __name__ == "__main__":
    main()
