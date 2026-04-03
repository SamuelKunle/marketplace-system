# Marketplace System

Small FastAPI backend I put together as a portfolio piece: listings, categories, and search/filtering wired through a thin service layer and an in-memory store so nothing sensitive needs to ship with the repo.

**Repository:** [github.com/SamuelKunle/marketplace-system](https://github.com/SamuelKunle/marketplace-system)

## Clone and run

Use **Python 3.11+** (3.12 is ideal — prebuilt wheels for dependencies save you a long compile on some setups).

```bash
git clone https://github.com/SamuelKunle/marketplace-system.git
cd marketplace-system
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

OpenAPI docs: `http://127.0.0.1:8000/docs`

## What’s in here

- `POST /api/v1/listings` — create a listing  
- `GET /api/v1/listings` — search (query, category, location, active-only)  
- `GET /api/v1/listings/{id}` — single listing  
- `GET /health` — health check  

Stack: **FastAPI**, **Pydantic v2**, **pytest** for tests. Persistence is intentionally in-memory for the demo.

## Layout

```text
marketplace-system/
├── app/
│   ├── api/routes/     # HTTP handlers
│   ├── schemas/        # request/response models
│   ├── services/       # listing logic + demo seed data
│   ├── store/          # in-memory storage
│   └── main.py
├── docs/
├── tests/
├── .env.example
├── requirements.txt
└── README.md
```

## Tests

```bash
pytest
```

## Roadmap (if I extend this)

Auth, Postgres, uploads, moderation, seller profiles — the usual next steps for a real marketplace.

More detail: [docs/architecture.md](docs/architecture.md).
