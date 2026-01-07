# src/etl_dummyjson/config.py

DWH_CONN_STR = "postgresql://jucal:monmotdepasse@localhost:5432/dwh"

BASE_URL = "https://dummyjson.com"

ENDPOINTS = {
    "users":    f"{BASE_URL}/users",
    "carts":    f"{BASE_URL}/carts",
    "products": f"{BASE_URL}/products",
}
