import pandas as pd
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

train = pd.read_csv("data/fraudTrain.csv")
test = pd.read_csv("data/fraudTest.csv")

merged = pd.concat([train, test], ignore_index= True)
merged["merchant"] = merged["merchant"].str.removeprefix("fraud_")
merged["is_fraud"] = merged["is_fraud"].astype(bool)

merged["zip"] = merged["zip"].astype(str)
merged["zip"] = merged["zip"].str.zfill(5)

merchants = merged[["merchant"]].drop_duplicates().sort_values("merchant").reset_index(drop=True)
merchants["merchant_id"]  = merchants.index + 1


customers = merged[["city", "state", "zip", "lat", "long", "city_pop","cc_num"]].drop_duplicates("cc_num").sort_values("cc_num").reset_index(drop=True)
customers["customer_id"]  = customers.index + 1


merged = merged.merge(merchants, on = "merchant", how = "left")
merged = merged.merge(customers[["cc_num", "customer_id"]], on = "cc_num", how = "left")

customers = customers.drop(columns="cc_num")

transactions = merged[["trans_num", "trans_date_trans_time", "merchant_id", "customer_id", "amt", "merch_lat", "merch_long", "category", "is_fraud"]]

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    with conn.cursor() as cur:
        cur.execute("TRUNCATE transactions, customers, merchants")

        with cur.copy("COPY merchants (merchant, merchant_id) FROM STDIN") as copy:
            for row in merchants.itertuples(index=False):
                copy.write_row(row)

        with cur.copy("COPY customers (city, state, zip, lat, long, city_pop, customer_id) FROM STDIN") as copy:
                    for row in customers.itertuples(index=False):
                        copy.write_row(row)
                        
        with cur.copy("COPY transactions (trans_num, trans_date_trans_time, merchant_id, customer_id, amt, merch_lat, merch_long, category, is_fraud) FROM STDIN") as copy:
                            for row in transactions.itertuples(index=False):
                                copy.write_row(row)




# print(len(merchants))
# print(merchants.head())
# print(len(customers))
# print(customers.head())
# print(customers["zip"].str.len().value_counts())

print(len(customers) == merged["cc_num"].nunique())

print(len(merged), len(transactions))
print(len(transactions) == len(train) + len(test))
print(transactions.isna().sum())
print(transactions.head())