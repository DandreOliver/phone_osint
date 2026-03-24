PLATFORMS = [
    "facebook.com",
    "instagram.com",
    "twitter.com",
    "linkedin.com",
    "gumtree.co.za",
    "olx.co.za",
    "yellowpages.co.za",
    "bizcommunity.com",
    "indeed.com",
    "pastebin.com"
]

def build_dorks(formats):
    queries = []
    for f in formats:
        for site in PLATFORMS:
            queries.append(f'site:{site} "{f}"')
        queries.append(f'"{f}"')
    return queries
