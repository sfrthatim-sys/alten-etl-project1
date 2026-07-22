import os

def quality_report(df):
    total_rows = len(df)
    total_columns = len(df.columns)

    missing_values = df.isnull().sum().sum()
    duplicate_rows = df.duplicated().sum()

    completeness = (
        (1 - missing_values / (total_rows * total_columns)) * 100
    )

    report = f"""
========= RAPPORT QUALITE =========

Nombre de lignes : {total_rows}
Nombre de colonnes : {total_columns}

Valeurs manquantes : {missing_values}
Lignes dupliquées : {duplicate_rows}

Complétude : {completeness:.2f} %

==================================
"""

    print(report)

 
    os.makedirs("reports", exist_ok=True)


    with open("reports/quality_report.txt", "w", encoding="utf-8") as f:
        f.write(report)

    print(" Rapport enregistré dans reports/quality_report.txt")

    if missing_values > 0:
        print("ALERTE : Des valeurs manquantes ont été détectées.")

    if duplicate_rows > 0:
        print(" ALERTE : Des lignes dupliquées ont été détectées.")

    if missing_values == 0 and duplicate_rows == 0:
        print("Aucune anomalie détectée. Les données sont conformes.")