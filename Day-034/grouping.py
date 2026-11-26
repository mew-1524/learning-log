result = df.groupby(
    ["Department", "City"]
)["Salary"].mean()

print(result)
#Sometimes groupby() produces a grouped index.
result = df.groupby(
    ["Department", "City"]
)["Salary"].agg(["sum", "mean", "max", "count"])

print(result)