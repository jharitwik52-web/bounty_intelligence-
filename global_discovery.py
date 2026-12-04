import datetime,json,urllib.request,urllib.parse
def collect():
    since=(datetime.date.today()-datetime.timedelta(days=7)).isoformat()
    url="https://www.contractsfinder.service.gov.uk/Published/Notices/OCDS/Search?"+urllib.parse.urlencode({"publishedFrom":since,"limit":100})
    with urllib.request.urlopen(url,timeout=40) as response:
        data=json.load(response)
    out=[]
    for r in data.get("releases",[]):
        t=r.get("tender") or {}
        title=t.get("title") or ""
        desc=t.get("description") or ""
        if not any(k in (title+" "+desc).lower() for k in ("software","digital","cloud","data platform","information technology","cyber security")): continue
        rid=r.get("id")
        if not rid: continue
        out.append({"source_url":"https://www.contractsfinder.service.gov.uk/Notice/"+urllib.parse.quote(rid,safe=""),"source_date":str(r.get("date",""))[:10],"company":(r.get("buyer") or {}).get("name",""),"evidence":title+" "+desc,"signal_type":"public_notice","review_required":True,"source_link_requires_verification":True})
    return out
if __name__=="__main__":
    print(json.dumps(collect(),indent=2))
