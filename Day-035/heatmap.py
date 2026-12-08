import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

numeric_df = df.select_dtypes(include="number")

correlation = numeric_df.corr()

print(correlation)

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Employee Data Correlation")

plt.show()