# src/etl_dummyjson/main.py

# main.py
from Extraction import extract_users, extract_carts, extract_products
from Transformation import transform_users, transform_products, transform_carts
from load import write_staging, create_core_tables


def run():
    # 1) Extraction
    users_data    = extract_users()
    carts_data    = extract_carts()
    products_data = extract_products()

    # 2) Transformation
    df_dim_users = transform_users(users_data)
    df_dim_products = transform_products(products_data)
    df_fact_carts, df_fact_cart_products = transform_carts(carts_data)

    # 3) Chargement staging
    write_staging(df_dim_users, "stg_users")
    write_staging(df_dim_products, "stg_products")
    write_staging(df_fact_carts, "stg_carts")
    write_staging(df_fact_cart_products, "stg_cart_products")

    # 4) Tables finales + vue
    create_core_tables()

    print("ETL terminé, tables et vue_top_clients prêtes.")

if __name__ == "__main__":
    run()
