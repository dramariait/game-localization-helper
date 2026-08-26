import pandas as pd

df = pd.read_csv("glossario.csv")

print(df)

print("Total de termos:", len(df))

print(df["projeto"].value_counts())

print(df["idioma_origem"].value_counts())