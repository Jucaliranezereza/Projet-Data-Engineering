# src/etl_dummyjson/load.py


# load.py
from sqlalchemy import create_engine, text
from configuration import DWH_CONN_STR  # et pas .configuration

def get_engine():
    return create_engine(DWH_CONN_STR)


def write_staging(df, table_name: str):
    engine = get_engine()
    df.to_sql(table_name, engine, if_exists="replace", index=False)

CREATE_TABLE_TEMPLATE = """
    CREATE TABLE IF NOT EXISTS {table} AS
    SELECT DISTINCT * FROM {staging};
"""

TABLES_STAGING = [
    ("dim_users",          "stg_users"),
    ("dim_products",       "stg_products"),
    ("fact_carts",         "stg_carts"),
    ("fact_cart_products", "stg_cart_products"),
]

def create_core_tables():
    engine = get_engine()
    with engine.begin() as conn:
        # tables dim / fact à partir du staging
        for table, staging in TABLES_STAGING:
            conn.execute(text(
                CREATE_TABLE_TEMPLATE.format(table=table, staging=staging)
            ))

        # vue top clients
        conn.execute(text("""
            CREATE OR REPLACE VIEW vue_top_clients AS
            SELECT
                u.user_id,
                u.first_name,
                u.last_name,
                SUM(fc.discounted_total) AS total_spent
            FROM fact_carts fc
            JOIN dim_users u ON fc.user_id = u.user_id
            GROUP BY u.user_id, u.first_name, u.last_name
            ORDER BY total_spent DESC;
        """))
