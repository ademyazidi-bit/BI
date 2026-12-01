from pathlib import Path

import pandas as pd


script_dir = Path(__file__).resolve().parent
project_dir = script_dir.parent
csv_path = project_dir / "data" / "marketing_campaign.csv"
xlsx_path = project_dir / "data" / "marketing_campaign.xlsx"
results_dir = script_dir / "profiling_results"

if xlsx_path.exists():
    df = pd.read_excel(xlsx_path)
    source_path = xlsx_path
elif csv_path.exists():
    df = pd.read_csv(csv_path, sep="\t")
    source_path = csv_path
else:
    raise FileNotFoundError("Aucun fichier marketing_campaign.csv ou marketing_campaign.xlsx n'a ete trouve.")

print("\n=== PROFILAGE DES DONNEES ===")
print("Source :", source_path)
print("Nombre de lignes :", len(df))
print("Nombre de colonnes :", len(df.columns))

if "Dt_Customer" in df.columns:
    invalid_before_conversion = int(df["Dt_Customer"].isna().sum())
    df["Dt_Customer"] = pd.to_datetime(df["Dt_Customer"], dayfirst=True, errors="coerce")

print("\nColonnes :")
for column in df.columns:
    print("-", column)

data_types = pd.DataFrame({
    "Colonne": df.columns,
    "Type": df.dtypes.astype(str).values,
})

missing = pd.DataFrame({
    "Colonne": df.columns,
    "Nombre_Null": df.isna().sum().values,
    "Pourcentage_Null": (df.isna().mean().values * 100).round(2),
})

cardinality = pd.DataFrame({
    "Colonne": df.columns,
    "Valeurs_Distinctes": df.nunique(dropna=True).values,
})

print("\nTypes de donnees :")
print(data_types.to_string(index=False))

print("\nValeurs NULL :")
print(missing.to_string(index=False))

complete_duplicates = int(df.duplicated().sum())
print("\nDoublons :")
print("Lignes totalement dupliquees :", complete_duplicates)

if "ID" in df.columns:
    duplicated_ids = int(df["ID"].duplicated().sum())
    distinct_duplicated_ids = int((df["ID"].value_counts(dropna=False) > 1).sum())
    print("Nombre d'occurrences en double des ID :", duplicated_ids)
    print("Nombre d'ID distincts apparaissant plusieurs fois :", distinct_duplicated_ids)
else:
    duplicated_ids = None
    distinct_duplicated_ids = None
    print("Nombre d'occurrences en double des ID : colonne ID absente")
    print("Nombre d'ID distincts apparaissant plusieurs fois : colonne ID absente")

if "Dt_Customer" in df.columns:
    converted_dates = df["Dt_Customer"]
    invalid_dates = int(converted_dates.isna().sum() - invalid_before_conversion)
    invalid_dates = max(invalid_dates, 0)

    if converted_dates.notna().any():
        minimum_date = converted_dates.min()
        maximum_date = converted_dates.max()
    else:
        minimum_date = None
        maximum_date = None

    print("\nDates Dt_Customer :")
    print("Dates invalides ou non convertibles :", invalid_dates)
    print("Date minimale :", minimum_date)
    print("Date maximale :", maximum_date)

    date_result = pd.DataFrame({
        "Indicateur": ["Nombre de lignes", "Nombre de dates invalides", "Date minimale", "Date maximale"],
        "Valeur": [len(df), invalid_dates,
                   minimum_date.strftime("%Y-%m-%d") if minimum_date is not None else "",
                   maximum_date.strftime("%Y-%m-%d") if maximum_date is not None else ""],
    })
else:
    print("\nDates Dt_Customer : colonne absente")
    date_result = pd.DataFrame({
        "Indicateur": ["Colonne presente"],
        "Valeur": ["Non"],
    })

print("\nCardinalite :")
print(cardinality.to_string(index=False))

profile = data_types.merge(missing, on="Colonne").merge(cardinality, on="Colonne")

duplicates_result = pd.DataFrame({
    "Indicateur": ["Nombre de lignes", "Lignes totalement dupliquees",
                   "Nombre d'occurrences en double des ID",
                   "Nombre d'ID distincts apparaissant plusieurs fois"],
    "Valeur": [len(df), complete_duplicates,
               duplicated_ids if duplicated_ids is not None else "Colonne ID absente",
               distinct_duplicated_ids if distinct_duplicated_ids is not None else "Colonne ID absente"],
})

results_dir.mkdir(parents=True, exist_ok=True)
profile.to_csv(results_dir / "profiling_columns.csv", index=False)
duplicates_result.to_csv(results_dir / "duplicates.csv", index=False)
date_result.to_csv(results_dir / "dates.csv", index=False)

print("\nResultats CSV enregistres dans :", results_dir)