from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Product(BaseModel):
    name: str
    price: int
    quantity: int
class UpdateProduct(BaseModel):
    name: str
    price: int
    quantity: int

products = [
  {
    "id": 101,
    "name": "Wireless Mouse",
    "price": 500,
    "quantity": 10
  },
  {
    "id": 102,
    "name": "Mechanical Keyboard",
    "price": 1800,
    "quantity": 7
  },
  {
    "id": 103,
    "name": "USB-C Charger",
    "price": 900,
    "quantity": 15
  },
  {
    "id": 104,
    "name": "Bluetooth Speaker",
    "price": 2200,
    "quantity": 5
  },
  {
    "id": 105,
    "name": "Laptop Stand",
    "price": 1200,
    "quantity": 12
  }
]

@app.get("/products")
def get_products():
    return products

@app.post("/products", status_code=201)
def add_product(product: Product):
    new_id = max((product["id"] for product in products), default=0) + 1
    new_product = {
        "id": new_id,
        "name": product.name,
        "price": product.price,
        "quantity": product.quantity
    }
    products.append(new_product)
    return {
        "message" : "Product added successfully",
        "product": new_product  
    }

@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product):
    for existing_product in products:
        if existing_product["id"] == product_id:
            existing_product.update(product.model_dump())
            return {
                "message": "Product updated successfully",
                "product": existing_product
            }
    raise HTTPException(status_code=404, detail="Product not found")