from fastapi import FastAPI
from src.app.routes import router

app = FastAPI(title="Smart Expense Tracker API")
app.include_router(router)
