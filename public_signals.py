"""Collect public federal procurement notices from the official Federal Register API.
Not a tender database: records are discovery leads, not verified contracts."""
import json, urllib.request, urllib.parse, datetime, re
def collect():
    params=urllib.parse.urlencode({"conditions[term]":"information technology procurement","conditions[publication_date][gte]":(datetime.date.today()-datetime.timedelta(days=30)).isoformat(),"per_page":100,"order":"newest"})
    url="https://www.federalregister.gov/api/v1/documents.json?"+params
    with urllib.request.urlopen(url,timeout=30) as response:
        data=json.load(response)
    out=[]
    for r in data.get("results",[]):
        title=r.get("title") or ""
        evidence=title+" "+(r.get("abstract") or "")
        if not re.search(r"technology|software|digital|cloud|data|procurement",evidence,re.I): continue
        if not r.get("html_url") or not r.get("publication_date"): continue
        out.append({"source_url":r["html_url"],"source_date":r["publication_date"],"evidence":evidence,"company":", ".join(a.get("name","") for a in r.get("agencies",[])),"signal_type":"public_notice","review_required":True})
    return out
if __name__=="__main__":
    print(json.dumps(collect(),indent=2))
