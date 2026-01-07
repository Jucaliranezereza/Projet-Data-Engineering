# src/etl_dummyjson/extract.py

import requests
from configuration import ENDPOINTS

def load_json(endpoint_key: str, data_key: str):
    url = ENDPOINTS[endpoint_key]
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()
    return data[data_key]

def extract_users():
    return load_json("users", "users")

def extract_carts():
    return load_json("carts", "carts")

def extract_products():
    return load_json("products", "products")
