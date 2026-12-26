# Example: fetch official pages, hash, diff, optionally summarise via LLM API
import hashlib, json, os, urllib.request
SOURCES=["https://ociservices.gov.in/","https://www.incometax.gov.in/"]
for url in SOURCES:
    try:
        data=urllib.request.urlopen(url,timeout=20).read()
        print(url, hashlib.sha256(data).hexdigest()[:12], len(data))
    except Exception as e:
        print(url,"ERROR",e)
print("LLM key present:", bool(os.getenv("LLM_API_KEY")))
