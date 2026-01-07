from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import text
from load import get_engine

engine = get_engine()

class TopClient(BaseModel):
    user_id: int
    first_name: str
    last_name: str
    total_spent: float

app = FastAPI(title="DummyJSON DWH API")

@app.get("/top-clients", response_model=List[TopClient])
def get_top_clients(limit: int = 10):
    query = text("""
        SELECT
            user_id,
            first_name,
            last_name,
            total_spent
        FROM vue_top_clients
        ORDER BY total_spent DESC
        LIMIT :limit;
    """)
    with engine.begin() as conn:
        rows = conn.execute(query, {"limit": limit}).mappings().all()
    return [TopClient(**row) for row in rows]
