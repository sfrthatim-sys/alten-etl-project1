import pandas as pd

def transform_data(df):
  
    df = df.drop_duplicates()

    df = df.dropna()

    df.columns = df.columns.str.lower()
    df.columns = df.columns.str.lower().str.replace("","_")

    return df