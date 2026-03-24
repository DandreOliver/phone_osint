def score_entities(entities):
    score = 0
    if entities.get("emails"):
        score += 5
    if entities.get("names"):
        score += 4
    if entities.get("usernames"):
        score += 2
    return score
