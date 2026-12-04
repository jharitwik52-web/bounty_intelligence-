"""Local champion candidate ranking; no outreach or external data transfer."""
import json
import sys

def rank_champions(records):
    results = []
    for r in records:
        if not r.get("name") or not r.get("company") or not r.get("opportunity_id"):
            continue
        evidence = r.get("evidence") or {}
        weights = {"problem_ownership":25,"influence":20,"internal_access":15,"relationship":15,"engagement":15,"advocacy":10}
        score = sum(w for k,w in weights.items() if isinstance(evidence.get(k),str) and evidence[k].strip())
        confirmed = bool(isinstance(evidence.get("advocacy"),str) and evidence["advocacy"].strip() and r.get("human_confirmed"))
        results.append({**r,"champion_score":score,"champion_status":"confirmed_advocate" if confirmed else "candidate","next_action":"Confirm internal support and buying process" if not confirmed else "Agree next steps and stakeholder introductions"})
    return sorted(results,key=lambda r:r["champion_score"],reverse=True)

if __name__ == "__main__":
    with open(sys.argv[1],encoding="utf-8") as f:
        print(json.dumps(rank_champions(json.load(f)),indent=2,ensure_ascii=False))
