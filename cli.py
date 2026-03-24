import argparse


def get_args():
    parser = argparse.ArgumentParser(description="Phone OSINT Tool")
    parser.add_argument("-n", "--number", required=True, help="Phone number")
    parser.add_argument("--no-graph", action="store_true", help="Disable graph")
    parser.add_argument("--limit", type=int, default=5, help="Results per query")
    return parser.parse_args()
