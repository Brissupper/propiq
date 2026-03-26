# PropIQ — AI Listing Writer

Generate professional property listings in 5 seconds using Claude AI.

## Setup (5 minutes)

### 1. Clone / download this folder

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set your Anthropic API key
Get your free API key at https://console.anthropic.com

```bash
# Mac/Linux
export ANTHROPIC_API_KEY=sk-ant-your-key-here

# Windows
set ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### 5. Run the app
```bash
uvicorn main:app --reload
```

Open http://localhost:8000 in your browser.

---

## Deploy to Render (free hosting)

1. Push this folder to a GitHub repo
2. Go to https://render.com → New Web Service
3. Connect your GitHub repo
4. Set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variable: `ANTHROPIC_API_KEY` = your key
6. Deploy — you get a free public URL

---

## Cost estimate

- Claude API: ~$0.002 per listing generated
- Render free tier: $0/month (750 hrs free)
- Supabase free tier: $0/month (when you add auth/DB)

At 20 agents generating 10 listings/day each:
- API cost: ~$4/month
- Revenue at $49/agent: $980/month
- **Margin: ~99%**

---

## Next features to build

1. **Lead scoring** — paste a lead's WhatsApp message, get a score 0-100
2. **Market report** — scrape public listings, summarise with AI
3. **Auth + billing** — Supabase auth + Stripe subscriptions
4. **Bulk generation** — upload CSV of properties, get all listings

---

## File structure

```
propiq/
├── main.py              ← FastAPI backend
├── requirements.txt     ← Python dependencies
├── README.md            ← This file
└── templates/
    └── index.html       ← Frontend UI
```
run via , uvicorn main:app --reload