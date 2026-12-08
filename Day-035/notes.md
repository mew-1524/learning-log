# Day 35 - Seaborn Data Visualization

## What is Seaborn?

Seaborn is a Python library used for statistical
data visualization.

## Import

import seaborn as sns
import matplotlib.pyplot as plt

## Charts

countplot() → Counts categories

barplot() → Compares numerical statistics

histplot() → Shows numerical distribution

boxplot() → Shows quartiles and potential outliers

scatterplot() → Shows relationships between variables

heatmap() → Displays values using colors

pairplot() → Compares multiple numerical variables

## Important Parameters

data → Dataset

x → X-axis variable

y → Y-axis variable

hue → Separates data by category

bins → Number of histogram intervals

annot=True → Displays values in heatmap

cmap → Sets heatmap color scheme

## Correlation

corr() → Calculates correlation

+1 → Perfect positive correlation

0 → No linear correlation

-1 → Perfect negative correlation

## Save Graph

plt.savefig("graph.png")

## Display Graph

plt.show()