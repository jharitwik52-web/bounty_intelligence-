"""Run: python commercial_app.py. Local-only dashboard; no external calls."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from html import escape
from commercial_pipeline import qualify

PAGE = """<!doctype html><meta charset=utf-8><title>Commercial Intelligence</title>
<style>body{font:16px system-ui;max-width:1050px;margin:40px auto;padding:20px;color:#172b45}textarea{width:100%;height:220px}button{padding:12px;background:#173d70;color:white;border:0}article{border:1px solid #ccd5df;padding:16px;margin:12px 0}small{color:#526477}</style>
<h1>Commercial Intelligence</h1><p>Worldwide enterprise opportunities | INR 2 crore target</p>
<p>Paste authorized JSON records. Data is processed locally and not stored.</p>
<form method=post><textarea name=records placeholder='[{"company":"Example","source_url":"https://example.com","source_date":"2026-01-01","evidence":"Synthetic example","signal_type":"buyer_request"}]'></textarea><p><button>Qualify opportunities</button></p></form>"""
class Handler(BaseHTTPRequestHandler):
    def respond(self, body, status=200):
        self.send_response(status)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("Cache-Control","no-store")
        self.end_headers()
        self.wfile.write(body.encode())
    def do_GET(self):
        self.respond(PAGE)
    def do_POST(self):
        from urllib.parse import parse_qs
        try:
            size=int(self.headers.get("Content-Length","0"))
            if not 0 < size <= 2000000:
                raise ValueError("Invalid request size")
            records=json.loads(parse_qs(self.rfile.read(size).decode())["records"][0])
            if not isinstance(records,list) or not all(isinstance(x,dict) for x in records):
                raise ValueError("Expected a JSON array of objects")
            ranked=qualify(records)
            body=PAGE+f"<h2>{len(ranked)} accepted records</h2>"
            for r in ranked:
                body+="<article><h3>"+escape(str(r["company"]))+"</h3><small>"+escape(str(r["tier"]))+" | score "+str(r["score"])+"</small><p>"+escape(str(r["evidence"]))+"</p><p>"+escape(str(r["source_url"]))+"</p><p>"+escape(str(r["next_action"]))+"</p></article>"
            self.respond(body)
        except (ValueError,KeyError,TypeError) as e:
            self.respond(PAGE+"<p>"+escape(str(e))+"</p>",400)
if __name__=="__main__":
    print("Open http://127.0.0.1:8765")
    HTTPServer(("127.0.0.1",8765),Handler).serve_forever()
