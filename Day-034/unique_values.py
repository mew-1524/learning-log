import pandas as pd

df = pd.read_csv("employees.csv")

print(df["Department"].unique())

print(df["Department"].nunique())

"""Difference:

unique() → Displays distinct values.

nunique() → Counts distinct values.

Try:
"""
print(df["City"].unique())
print(df["City"].nunique())