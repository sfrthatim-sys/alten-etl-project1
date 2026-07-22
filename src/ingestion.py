import pandas as pd

def extract_data():
    df = pd.read_csv("data/raw/Updated_Car_Sales_Data_dirty.csv")

    print(" Donnees extraites ")
    print(df.head())

    print(f"\nNombre de lignes : {len(df)}")
    print(f"Nombre de colonnes : {len(df.columns)}")

    return df