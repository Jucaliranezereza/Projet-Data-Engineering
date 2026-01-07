# src/etl_dummyjson/transform.py

import pandas as pd

# Colonnes des dimensions / faits
USER_COLS = [
    "id", "firstName", "lastName", "age",
    "gender", "email", "phone", "username",
]

PRODUCT_COLS = [
    "id", "title", "description",
    "price", "discountPercentage",
    "rating", "stock", "brand", "category",
]

FACT_CARTS_COLS = [
    "id", "userId", "total",
    "discountedTotal", "totalProducts", "totalQuantity",
]

FACT_CART_PRODUCTS_COLS = [
    "cart_id", "user_id", "product_id",
    "title", "price", "quantity", "total",
    "discountPercentage", "discountedTotal",
]

def transform_users(users_data):
    df_users = pd.DataFrame(users_data)
    return df_users[USER_COLS].rename(columns={
        "id": "user_id",
        "firstName": "first_name",
        "lastName": "last_name",
    })

def transform_products(products_data):
    df_prod = pd.DataFrame(products_data)
    return df_prod[PRODUCT_COLS].rename(columns={
        "id": "product_id",
    })

def transform_carts(carts_data):
    df_carts_raw = pd.DataFrame(carts_data)

    # fact_carts
    df_fact_carts = df_carts_raw[FACT_CARTS_COLS].rename(columns={
        "id": "cart_id",
        "userId": "user_id",
        "discountedTotal": "discounted_total",
        "totalProducts": "total_products",
        "totalQuantity": "total_quantity",
    })

    # fact_cart_products : explode + json_normalize (sans boucle manuelle)
    df_exploded = df_carts_raw[["id", "userId", "products"]].explode("products")
    df_prod_cols = pd.json_normalize(df_exploded["products"])

    df_fact_cart_products = pd.concat(
        [
            df_exploded[["id", "userId"]].rename(
                columns={"id": "cart_id", "userId": "user_id"}
            ),
            df_prod_cols.rename(columns={"id": "product_id"}),
        ],
        axis=1,
    )

    df_fact_cart_products = df_fact_cart_products[FACT_CART_PRODUCTS_COLS]

    return df_fact_carts, df_fact_cart_products
