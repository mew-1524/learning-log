import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

sns.countplot(data=df, x="Department")

plt.title("Employees by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

plt.show()