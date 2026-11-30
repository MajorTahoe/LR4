from fastapi import FastAPI

from app.database import check_connection
from app.routers import bookmarks


app = FastAPI(
    title="Bookmark Manager API",
    version="1.0.0"
)

# Проверка доступа к БД
@app.on_event("startup")
def startup():
    check_connection()


app.include_router(bookmarks.router)
