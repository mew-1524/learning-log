import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

sns.pairplot(
    df,
    vars=["Age", "Salary", "Experience", "Performance"],
    hue="Department"
)

plt.show()