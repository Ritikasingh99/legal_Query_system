# AI-Powered Legal Situation Analysis System

This repository implements an AI-driven tool allowing users to describe real-life scenarios in natural language and receive relevant Indian legal provisions. The backend uses FastAPI with PostgreSQL for structured data storage and vector embeddings for semantic retrieval. A Streamlit frontend provides an interactive dashboard.

## Features

- Natural language query interface
- Semantic search over legal statutes (Bharatiya Nyaya Sanhita, IT Act, etc.)
- FastAPI backend with PostgreSQL + SQLAlchemy
- Local sentence-transformer embeddings (no cloud API required)
- Streamlit UI with disclaimer

## Getting Started

1. Create a Python virtual environment and install dependencies:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```
2. Configure PostgreSQL credentials in a `.env` file. You can copy the provided `.env.example` and edit it:
   ```bash
   cp .env.example .env          # Windows: copy .env.example .env
   # then open `.env` and set DATABASE_URL to your database
   ```
   The `DATABASE_URL` value is **required**. The OpenAI key is optional and only needed if you decide to switch back to the cloud embeddings.
3. Run database migrations (`alembic` configuration will be added).
4. Start backend: `uvicorn backend.main:app --reload`
5. In another terminal, launch frontend:
```bash
streamlit run frontend/app.py
```

## Deployment

The example app can be deployed on modern cloud platforms such as Render (backend) and Vercel (frontend). A simple Docker-based configuration is provided so you can spin up a public demo and share the URLs on your resume.

### Render (backend)
1. Connect this repository to Render and enable `render.yaml` support.
2. The `render.yaml` file defines two web services:
   * **legal-api-backend** – uses `Dockerfile.backend` and exposes `uvicorn` on port 8000.
   * **legal-frontend** – uses `Dockerfile.frontend` and runs Streamlit on port 8501.
3. In the Render dashboard (or via CLI) set the `DATABASE_URL` environment variable for the backend service. The frontend will talk to the backend by hostname (e.g. `https://legal-api-backend.onrender.com`).
4. Run the migrations and seed data (you can execute `alembic upgrade head` and `python scripts/seed.py` via the dashboard shell). If you prefer, build a small startup script.

### Vercel (frontend)
Vercel can build arbitrary containers using a `Dockerfile`. We use the same `Dockerfile.frontend`:

1. Install the Vercel CLI (`npm i -g vercel`) and run `vercel login`.
2. From the repo root execute `vercel` and follow the prompts. Vercel will detect `vercel.json` and use the Docker builder.
3. When prompted for environment variables, supply the URL or key needed so the frontend can reach your backend service.

> **Note:** Streamlit apps are long‑running processes, which is why we use Docker on Vercel. You could also host the UI on Render and use Vercel for the API, but it’s more common to keep the UI on a static‑friendly host (e.g. an S3 bucket) and call the API as needed.

## Disclaimer
This tool is for informational purposes only and does not provide legal advice.
