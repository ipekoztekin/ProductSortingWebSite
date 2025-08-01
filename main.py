from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import get_db_connection

app = FastAPI()

# CORS (frontend erişimi için)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/products")
def get_products():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT TOP (1000) ID, NAME, RESIM1, FIYAT, satisDurumu, STOK FROM urunTablo")
    products = []
    for row in cursor.fetchall():
        products.append({
            "id": row.ID,
            "name": row.NAME,
            "image": row.RESIM1,
            "price": row.FIYAT,
            "status": row.satisDurumu,
            "stock": row.STOK
        })
    conn.close()
    return products

@app.post("/update_status/{product_id}/{status}")
def update_status(product_id: int, status: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE urunTablo SET satisDurumu = ? WHERE ID = ?", status, product_id)
    conn.commit()
    conn.close()
    return {"message": "Status updated successfully"}
