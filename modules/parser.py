import re

def extract_entities(text):
    emails = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    names = re.findall(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b", text)
    usernames = re.findall(r"@[A-Za-z0-9_]+", text)

    return {
        "emails": list(set(emails)),
        "names": list(set(names)),
        "usernames": list(set(usernames))
    }
