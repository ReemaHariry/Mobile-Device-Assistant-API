# Mobile Device Assistant API

## Run

Install the dependencies, then copy `.env.example` to `.env` and set `OPENAI_API_KEY`.

```bash
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs) to try both routes. The first search downloads the embedding model.

| Route | Example JSON body |
| --- | --- |
| `POST /extract` | `{"text":"Samsung Galaxy S24 Ultra is a 2024 flagship with a 6.8-inch Dynamic AMOLED display, a 5000 mAh battery and a 200 MP camera."}` |
| `POST /search` | `{"q":"best phone for low light photography"}` |
