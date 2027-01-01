import pandas as pd

train = pd.read_csv("data/fraudTrain.csv")
test = pd.read_csv("data/fraudTest.csv")

merged = pd.concat([train, test], ignore_index= True)
merged["merchant"] = merged["merchant"].str.removeprefix("fraud_")

merged["zip"] = merged["zip"].astype(str)
merged["zip"] = merged["zip"].str.zfill(5)

merchants = merged[["merchant"]].drop_duplicates().sort_values("merchant").reset_index(drop=True)
merchants["merchant_id"]  = merchants.index + 1


customers = merged[["city", "state", "zip", "lat", "long", "city_pop","cc_num"]].drop_duplicates("cc_num").sort_values("cc_num").reset_index(drop=True)
customers["customer_id"]  = customers.index + 1

merged = merged.merge(merchants, on = "merchant", how = "left")
merged = merged.merge(customers, on = "cc_num", how = "left")

transactions = merged[["trans_num", "trans_date_trans_time", "merchant_id", "customer_id", "amt", "merch_lat", "merch_long", "category", "is_fraud"]]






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