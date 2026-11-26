import pandas as pd

df = pd.read_csv("employees.csv")

print(df.loc[0])

print(df.loc[0, "Name"])

#Select multiple rows:
print(df.loc[0:3])

#Select particular columns
print(df.loc[:, ["Name", "Salary"]])

#Select first three rows and first two columns:
print(df.iloc[0:3, 0:2])
