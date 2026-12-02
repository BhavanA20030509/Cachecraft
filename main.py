from fastapi import FastAPI
from fastapi import HTTPException
app=FastAPI()
@app.get('/')
def root():
    return {"message":"welcome to cachecraft"}
@app.get('/health')
def get_health():
    return{"status":"application is running"}

@app.get('/Products')
def products():
    return [
        {'id':1,'name':"laptop","price":70000,"category":"gadgets"},
        {'id':2,'name':"smartphone","price":90000,"category":"gadgets"},
        {'id':3,'name':"headphone","price":5000,"category":"gadgets"}
    ]

@app.get('/products/{products_id}')
def get_products(products_id: int):
    for product in products():
        if product["id"] == products_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )

