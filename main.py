import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel
import urllib.request
import urllib.error
import json

app = FastAPI(title="PropIQ – AI Listing Writer")

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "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")

class ListingRequest(BaseModel):
    property_type: str
    location: str
    price: str
    size: str
    bedrooms: str
    bathrooms: str
    features: str
    tone: str = "professional"

SYSTEM_PROMPT = """You are PropIQ, an expert real estate copywriter specialising in 
African property markets, especially Kenya. You write compelling, accurate property 
listings that attract serious buyers. 

Your listings always:
- Open with a punchy headline (no "Introducing" or "Welcome to")
- Paint a lifestyle picture in the first paragraph
- List key features naturally within prose, not as bullet points
- Close with a clear call to action mentioning the price
- Stay between 180-250 words
- Feel human, warm and aspirational — never corporate or robotic

Respond with ONLY the listing text. No preamble, no explanations."""

def build_prompt(req: ListingRequest) -> str:
    return f"""Write a property listing with these details:

Property type: {req.property_type}
Location: {req.location}
Price: {req.price}
Size: {req.size}
Bedrooms: {req.bedrooms}
Bathrooms: {req.bathrooms}
Key features: {req.features}
Tone: {req.tone}

Write the full listing now."""

@app.get("/", response_class=HTMLResponse)
async def index():
    with open("templates/index.html") as f:
        return f.read()

@app.post("/generate")
async def generate_listing(req: ListingRequest):
    if not OPENROUTER_API_KEY:
        raise HTTPException(status_code=500, detail="OPENROUTER_API_KEY not set")

    payload = json.dumps({
        "model": "openrouter/auto",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_prompt(req)}
        ],
        "max_tokens": 600,
        "temperature": 0.7,
        "stream": True
    }).encode("utf-8")

    def stream():
        try:
            request = urllib.request.Request(
                "https://openrouter.ai/api/v1/chat/completions",
                data=payload,
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "http://localhost:8000",
                    "X-Title": "PropIQ"
                }
            )
            with urllib.request.urlopen(request) as response:
                for raw_line in response:
                    line = raw_line.decode("utf-8").strip()
                    if line.startswith("data: "):
                        data = line[6:]
                        if data == "[DONE]":
                            break
                        try:
                            chunk = json.loads(data)
                            delta = chunk["choices"][0]["delta"].get("content", "")
                            if delta:
                                yield delta
                        except Exception:
                            continue
        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8")
            yield f"\nError from OpenRouter: {error_body}"

    return StreamingResponse(stream(), media_type="text/plain")

@app.get("/health")
async def health():
    return {"status": "ok", "service": "PropIQ (OpenRouter)"}
