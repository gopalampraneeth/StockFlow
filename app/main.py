from fastapi import FastAPI
from app.database.database import engine,Base
from app.routers import product,category,supplier,stock,sales

app = FastAPI()
app.include_router(product.router)
app.include_router(category.router)
app.include_router(supplier.router)
app.include_router(stock.router)
app.include_router(sales.router)
Base.metadata.create_all(bind=engine)

