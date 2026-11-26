import pandas as pd

df = pd.read_csv("employees.csv")

print("EMPLOYEE DATA ANALYSIS")

# 1. Total employees
print("\nTotal Employees:")
print(len(df))

# 2. Departments
print("\nDepartments:")
print(df["Department"].unique())

# 3. Employees in each department
print("\nDepartment Count:")
print(df["Department"].value_counts())

# 4. Average salary
print("\nAverage Salary:")
print(df["Salary"].mean())

# 5. Highest paid employees
print("\nTop 3 Salaries:")
print(df.nlargest(3, "Salary"))

# 6. Mumbai employees
print("\nMumbai Employees:")
print(df[df["City"] == "Mumbai"])

# 7. IT department employees
print("\nIT Employees:")
print(df.query("Department == 'IT'"))

# 8. Average salary by department
print("\nAverage Salary by Department:")
print(df.groupby("Department")["Salary"].mean())

# 9. Department and city analysis
print("\nDepartment and City Analysis:")
print(
    df.groupby(["Department", "City"])["Salary"]
    .mean()
    .reset_index()
)

# 10. Save report
df.to_csv("employee_report.csv", index=False)

print("\nReport Saved Successfully!")