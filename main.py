from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from pathlib import Path
from pydantic import BaseModel

import string
import json
# Base62 alphabet: 0-9, A-Z, a-z
BASE62_ALPHABET = string.digits + string.ascii_uppercase + string.ascii_lowercase

def base62_encode(num: int) -> str:
    """Encodes a positive integer into a Base62 string."""
    if num == 0:
        return BASE62_ALPHABET[0]
    encoded = []
    while num > 0:
        num, rem = divmod(num, 62)
        encoded.append(BASE62_ALPHABET[rem])
    return ''.join(reversed(encoded))

def base62_decode(s: str) -> int:
    """Decodes a Base62 string back into a positive integer."""
    num = 0
    for char in s:
        num = num * 62 + BASE62_ALPHABET.index(char)
    return num




app = FastAPI()



class URL_Model(BaseModel):
    url: str

@app.get("/")
def root():
    html_page = Path("index.html")
    html_content = html_page.read_text()
    return HTMLResponse(content=html_content)

@app.post("/short")
def return_short_url(request: URL_Model):
    from data import urls
    long_url = request.url
    encoded = base62_encode(urls["counter"])
    urls["counter"] += 1
    short_url = f"http://127.0.0.1:8000/sh/{encoded}"
    urls[short_url] = long_url
    with open('data.py', 'w') as f:
        f.write(f"urls = {json.dumps(urls, indent=4)}\n")
    return {"shortened_url" : short_url}

@app.get("/sh/{id}")
def route_redirect(id: str, request: Request):
    from data import urls
    full_url = str(request.url)
    long_url = urls[full_url]
    if long_url:
        return RedirectResponse(url=long_url)
    else:
        return {"Error": "URL not found"}