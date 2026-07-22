from ingestion import extract_data
from transform import transform_data
from quality import quality_report
import os

df = extract_data()

print("Avant transformation :", len(df))


df = transform_data(df)

print("Après transformation :", len(df))
print(df.head())


df.to_csv("data/silver/cleaned_data.csv", index=False)

print(" Données sauvegardées dans data/silver/cleaned_data.csv")


quality_report(df)