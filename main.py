
from fastapi import FastAPI,Request
from mockData import products

app = FastAPI()

@app.get("/")
def home():
    return "Welcome to FastAPI Series!"


@app.get("/products")
def get_products():
    return products


#Query params
@app.get("/products/search")
def get_product(request: Request):
    query_params = dict(request.query_params)
    return query_params


#Path params

@app.get("/products/{id}")
def get_one_product(id: int):
    for product in products:
        if product["id"] == id:
            return product
    return {"error": "Product not found"}





