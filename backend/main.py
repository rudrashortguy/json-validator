"""
JSON Schema validator
"""

from fastapi import FastAPI
import import json
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="json-validator", description="JSON Schema validator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "json-validator"}


@app.get("/api/info")
async def info():
    return {"name": "json-validator", "description": "JSON Schema validator"}
