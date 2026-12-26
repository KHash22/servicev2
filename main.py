from fastapi             import Depends, FastAPI, Request
from fastapi.responses   import JSONResponse
from dotenv              import load_dotenv
from contextlib          import asynccontextmanager
from db                  import Base, engine, get_session, query_text
from sqlalchemy          import text

import pandas as pd
import os

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield
    engine.dispose()

app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/api/health")
def get_health(name: str):
    return {"status": "ok",
            "name": name}

@app.get("/api/prices")
def get_prices(series_id: int):
    with engine.connect() as conn:
        return conn.execute(query_text('practice3.sql'), {"series_id": series_id}).mappings().all()