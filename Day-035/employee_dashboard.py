import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

sns.set_theme(style="whitegrid")

# 1. Employees by Department
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Department")

plt.title("Employees by Department")
plt.savefig("department_count.png")
plt.show()

# 2. Average Salary by Department
plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="Department", y="Salary")

plt.title("Average Salary by Department")
plt.savefig("average_salary.png")
plt.show()

# 3. Salary Distribution
plt.figure(figsize=(8, 5))

sns.histplot(data=df, x="Salary", bins=5)

plt.title("Salary Distribution")
plt.savefig("salary_distribution.png")
plt.show()

# 4. Experience vs Salary
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Experience",
    y="Salary",
    hue="Department"
)

plt.title("Experience vs Salary")
plt.savefig("experience_salary.png")
plt.show()

# 5. Correlation Heatmap
plt.figure(figsize=(9, 6))

correlation = df.select_dtypes(include="number").corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm")

plt.title("Employee Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

print("Employee Dashboard Created Successfully!")