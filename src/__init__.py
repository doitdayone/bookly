from fastapi import FastAPI
from src.books.routes import book_router
from contextlib import asynccontextmanager
from src.db.main import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Application is starting...")
    await init_db()
    yield
    print("Application is shutting down...")
    

version = "v1"

app = FastAPI(
    title="Bookly",
    description="A REST API for book review web service",
    version=version,
    lifespan=lifespan
)
app.include_router(book_router, prefix=f"/{version}/books", tags=['books'])

