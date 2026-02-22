from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import search

app = FastAPI(title="Legal Situation Analysis API")

# allow calls from any origin (suitable for a demo); tighten for production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(search.router)
