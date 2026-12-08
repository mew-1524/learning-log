import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

sns.set_theme(style="whitegrid")

print(df.head())

plt.show()