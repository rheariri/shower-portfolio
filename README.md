# Which way do you face in the shower?

A playful debate: type an argument for facing toward or away from the showerhead, and an
AI judge (Azure OpenAI, gpt-5-mini) scores it and sways the result.

## Files

```
shower.html                 layout 1 (opens at the site root)
shower-b.html               layout 2, with shower + faucet sounds
shower-with-bubbles.html    bubbles variant
api/score.py                POST /api/score: the AI judge (runs on Vercel)
server.py                   local dev server: static files + the same /api/score
fonts/                      Reenie Beanie (SIL Open Font License) for visitors without it installed
*.wav                       sound effects used by shower-b.html
vercel.json                 hosting config
requirements.txt            Python packages for the judge
.env.example                template for your local key file
```

## Hosting (free)

The pages are static, but scoring needs the Azure key, which must stay secret. So the site
is hosted on **Vercel's free Hobby plan**: it serves the pages and runs `api/score.py` as a
serverless function at the same `/api/score` address the pages already call, with the key
stored in Vercel's settings rather than in the code.

Step-by-step (no terminal): see **[DEPLOY.md](DEPLOY.md)**.

## Running locally

1. Copy `.env.example` to `.env` and paste your Azure key into it.
2. `pip install -r requirements.txt`
3. `python3 server.py` and open http://localhost:8000/shower.html
