"""Normalize authorized CSV/JSON exports locally; no scraping or credentials."""
import csv
import json
import sys
from pathlib import Path

def ingest(paths):
    seen=set()
    for path in paths:
        p=Path(path)
        with p.open(encoding="utf-8-sig",newline="") as f:
            rows=csv.DictReader(f) if p.suffix.lower()==".csv" else json.load(f)
            for row in rows:
                if not isinstance(row,dict):
                    continue
                url=str(row.get("source_url") or row.get("postUrl") or row.get("postLink") or "").strip()
                evidence=str(row.get("evidence") or row.get("postText") or row.get("text") or "").strip()
                if not url or not evidence:
                    continue
                key=(url,evidence)
                if key in seen:
                    continue
                seen.add(key)
                yield {"source_url":url,"evidence":evidence,"company":row.get("company") or row.get("companyName") or "", "source_date":str(row.get("source_date") or row.get("publishedAt") or "")[:10],"signal_type":row.get("signal_type","unclassified"),"verified_budget_inr":row.get("verified_budget_inr"),"budget_evidence":row.get("budget_evidence"),"estimated_contract_inr":row.get("estimated_contract_inr"),"estimate_rationale":row.get("estimate_rationale"),"decision_maker":row.get("decision_maker"),"warm_intro":row.get("warm_intro"),"competitor_evidence":row.get("competitor_evidence")}
if __name__=="__main__":
    print(json.dumps(list(ingest(sys.argv[1:])),ensure_ascii=False,indent=2))
