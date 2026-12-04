"""Rank manually collected or authorized public commercial signals."""
import json
import sys

WEIGHTS = {"intent":25,"budget":20,"urgency":15,"competitor_engagement":10,"recurrence":10,"feasibility":10,"differentiation":5,"acquisition":5}
def rank(records):
    output = []
    seen = set()
    for r in records:
        url = r["source_url"]
        if not url.startswith(("https://","http://")) or not r.get("date") or not r.get("evidence"):
            continue
        key = (url, r["product"].strip().lower())
        if key in seen:
            continue
        seen.add(key)
        scores = r.get("scores",{})
        score = sum(w*max(0,min(1,float(scores.get(k,0)))) for k,w in WEIGHTS.items())
        output.append(dict(r,score=round(score,2),status="human verification required"))
    return sorted(output,key=lambda r:r["score"],reverse=True)

if __name__ == "__main__":
    print(json.dumps(rank(json.load(sys.stdin)),indent=2))
