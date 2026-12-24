#!/usr/bin/env python3
"""배포가 끝난 뒤 실행: 바뀐 주소를 네이버와 빙에 알려요. (구글은 IndexNow를 받지 않아요)"""
import json, os, re, urllib.request, urllib.error
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
key = open(os.path.join(R, "src/indexnow.key")).read().strip()
urls = re.findall(r"<loc>(.*?)</loc>", open(os.path.join(R, "sitemap.xml")).read())
host = urls[0].split("/")[2]
data = json.dumps({"host": host, "key": key, "keyLocation": f"https://{host}/{key}.txt", "urlList": urls}).encode()
for ep in ["https://searchadvisor.naver.com/indexnow", "https://www.bing.com/indexnow"]:
    try:
        q = urllib.request.Request(ep, data, {"Content-Type": "application/json; charset=utf-8"})
        print(ep, urllib.request.urlopen(q, timeout=20).status)
    except urllib.error.HTTPError as x:
        print(ep, x.code, x.read()[:200])
