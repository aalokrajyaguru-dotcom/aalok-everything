#!/usr/bin/env python3
"""Fetch configured RSS/Atom feeds and append deduplicated candidates for human review.
Never publishes directly to the verified archive."""
import json, hashlib, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCES=ROOT/"data/sources.json"
QUEUE=ROOT/"data/review-queue.json"
ENTRIES=ROOT/"data/entries.json"
def read(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default
def text(node, names):
    for name in names:
        found=node.find(name)
        if found is not None and found.text: return found.text.strip()
    return ""
def parse_feed(xml, source):
    root=ET.fromstring(xml); out=[]
    # RSS 2.0
    for item in root.findall(".//item"):
        title=text(item,["title"]); link=text(item,["link"]); date=text(item,["pubDate","{http://purl.org/dc/elements/1.1/}date"])
        if title and link: out.append((title,link,date))
    # Atom
    ns={"a":"http://www.w3.org/2005/Atom"}
    for item in root.findall(".//a:entry",ns):
        title=text(item,["{http://www.w3.org/2005/Atom}title"])
        link=""
        for el in item.findall("a:link",ns):
            if el.attrib.get("rel","alternate")=="alternate": link=el.attrib.get("href",""); break
        date=text(item,["{http://www.w3.org/2005/Atom}published","{http://www.w3.org/2005/Atom}updated"])
        if title and link: out.append((title,link,date))
    return out
def main():
    cfg=read(SOURCES,{"sources":[]}); queue=read(QUEUE,{"schema_version":1,"candidates":[]}); entries=read(ENTRIES,{"entries":[]})
    known={c.get("id") for c in queue["candidates"]}
    # Do not rediscover records that have already been verified and published.
    known.update(hashlib.sha256(e.get("url","").strip().encode()).hexdigest() for e in entries.get("entries",[]) if e.get("url"))
    added=0; failures=[]
    for source in cfg.get("sources",[]):
        url=source.get("feed_url")
        if not url: continue
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"ReadingLedgerResearchBot/1.0 (public RSS metadata; contact via repository)","Accept":"application/rss+xml, application/atom+xml, application/xml, text/xml"})
            with urllib.request.urlopen(req,timeout=25) as response: raw=response.read(3_000_000)
            for title,link,published in parse_feed(raw,source):
                digest=hashlib.sha256(link.strip().encode()).hexdigest()
                if digest in known: continue
                queue["candidates"].append({"id":digest,"title":title,"url":link,"published_raw":published or None,"people":source.get("people",[]),"source_id":source.get("id"),"source_name":source.get("name"),"discovered_at":datetime.now(timezone.utc).isoformat(),"status":"needs-human-verification"})
                known.add(digest); added+=1
        except Exception as exc: failures.append({"source_id":source.get("id"),"error":str(exc)[:300]})
    queue["updated_at"]=datetime.now(timezone.utc).isoformat()
    QUEUE.write_text(json.dumps(queue,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"New candidates: {added}; configured feeds: {len(cfg.get('sources',[]))}; failures: {len(failures)}")
    for failure in failures: print("FEED ERROR",failure)
if __name__=="__main__": main()
