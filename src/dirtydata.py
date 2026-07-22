import pandas as pd
import os


df = pd.read_csv("data/start/Updated_Car_Sales_Data.csv")


duplicates = df.head(100)


dirty_df = pd.concat([df, duplicates], ignore_index=True)

os.makedirs("data/raw", exist_ok=True)
dirty_df.to_csv("data/raw/Updated_Car_Sales_Data_Dirty.csv", index=False)

print("Dataset original :", len(df), "lignes")
print("Dataset avec doublons :", len(dirty_df), "lignes")
print("Doublons ajoutés :", len(dirty_df) - len(df))