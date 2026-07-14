from fastapi import FastAPI

from app.database import Base, engine
from app.models import product  # noqa: F401
from app.routers.product import router as product_router


app = FastAPI(title="Product Management API")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    return {"message": "Product Management API is running"}


app.include_router(product_router)