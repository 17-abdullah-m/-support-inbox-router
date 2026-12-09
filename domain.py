"""Route a message using matched phrases and draft a relevant first reply."""


def decide(d):
    matches = []
    for team, phrases, reply in d["routes"]:
        hits = [p for p in phrases if p.casefold() in d["message"].casefold()]
        if hits:
            matches.append((len(hits), team, hits, reply))
    if not matches:
        return {"team": "general", "reply": "Could you share more detail?"}
    _, team, hits, reply = max(matches)
    return {"team": team, "matched": hits, "reply": reply}
