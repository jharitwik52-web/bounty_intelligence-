"""Offline commercial pipeline. No network calls or automatic outreach."""
import json
import sys
from datetime import date
from urllib.parse import urlparse

def qualify(records):
    seen = set()
    output = []
    for r in records:
        url = str(r.get("source_url", "")).strip()
        company = str(r.get("company", "")).strip()
        evidence = str(r.get("evidence", "")).strip()
        if not company or not evidence or urlparse(url).scheme not in ("https", "http") or not urlparse(url).netloc:
            continue
        try:
            published = date.fromisoformat(r["source_date"])
            if published > date.today():
                continue
            budget = float(r.get("verified_budget_inr") or 0)
            estimate = float(r.get("estimated_contract_inr") or 0)
        except (ValueError, TypeError, KeyError):
            continue
        key = (company.casefold(), str(r.get("requirement", evidence)).casefold())
        if key in seen:
            continue
        seen.add(key)
        direct = r.get("signal_type") in ("rfp", "buyer_request", "vendor_replacement")
        budget_verified = budget >= 20000000 and bool(r.get("budget_evidence"))
        plausible = estimate >= 20000000 and bool(r.get("estimate_rationale"))
        tier = "verified_budget_review" if direct and budget_verified else "estimated_enterprise_review" if direct and plausible else "direct_demand_unpriced" if direct else "growth_or_secondary"
        score = 30*direct + 25*budget_verified + 12*(plausible and not budget_verified) + 10*bool(r.get("decision_maker")) + 10*bool(r.get("warm_intro")) + 5*bool(r.get("competitor_evidence"))
        output.append({**r, "tier":tier,"score":score,"next_action":"Verify eligibility, budget and buyer; prepare scoped paid discovery offer" if direct else "Validate external buying intent before proposing work"})
    return sorted(output,key=lambda r:r["score"],reverse=True)

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        records = json.load(f)
    print(json.dumps(qualify(records),indent=2,ensure_ascii=False))
