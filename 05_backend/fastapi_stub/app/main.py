from fastapi import FastAPI

from app.routers import health, predict

app = FastAPI(title="cvrtsp-labs API", version="0.1.0")
app.include_router(health.router)
app.include_router(predict.router)
