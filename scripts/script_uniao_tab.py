import pandas as pd
from pathlib import Path

BASE = Path(r"C:\Users\Rodrigo\Downloads\archive")

customers = pd.read_csv(BASE / "olist_customers_dataset.csv")
orders = pd.read_csv(BASE / "olist_orders_dataset.csv")
order_items = pd.read_csv(BASE / "olist_order_items_dataset.csv")
products = pd.read_csv(BASE / "olist_products_dataset.csv")
payments = pd.read_csv(BASE / "olist_order_payments_dataset.csv")
reviews = pd.read_csv(BASE / "olist_order_reviews_dataset.csv")
sellers = pd.read_csv(BASE / "olist_sellers_dataset.csv")
translation = pd.read_csv(BASE / "product_category_name_translation.csv")

df = (
    orders
    .merge(customers, on="customer_id", how="left")
    .merge(order_items, on="order_id", how="left")
    .merge(products, on="product_id", how="left")
    .merge(translation, on="product_category_name", how="left")
    .merge(sellers, on="seller_id", how="left")
    .merge(payments, on="order_id", how="left")
    .merge(reviews, on="order_id", how="left")
)

print(f"Linhas: {df.shape[0]:,}")
print(f"Colunas: {df.shape[1]}")

df.to_csv(
    "olist_dataset_completo.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Arquivo salvo com sucesso!")