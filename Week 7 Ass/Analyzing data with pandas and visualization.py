#!/usr/bin/env python
# coding: utf-8

# In[4]:


# Analyzing Data with Pandas and Visualizing Results with Matplotlib

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Task 1: Load and Explore the Dataset


try:
    # Load the Iris dataset from sklearn
    iris = load_iris(as_frame=True)
    df = iris.frame   # pandas DataFrame
    
    # Display the first few rows
    print("First 5 rows of the dataset:\n")
    display(df.head())
    
    # Check the structure of the dataset
    print("\nDataset info:")
    print(df.info())
    
    # Check for missing values
    print("\nMissing values per column:")
    print(df.isnull().sum())
    
    # Clean dataset (no missing values here, but generally you'd do:)
    df = df.dropna()  # drop missing values if they existed

except FileNotFoundError:
    print("Error: Dataset file not found.")
except Exception as e:
    print("An error occurred while loading the dataset:", e)

# Task 2: Basic Data Analysis


# Basic statistics
print("\nDescriptive statistics:")
display(df.describe())

# Group by species and compute mean for numerical columns
grouped = df.groupby("target").mean()
print("\nMean values per species (grouped):")
display(grouped)

# Rename target values using iris.target_names for readability
df['species'] = df['target'].map({i: name for i, name in enumerate(iris.target_names)})

# Interesting observation
print("\nObservations:")
print("- Setosa generally has smaller petal lengths and widths compared to Versicolor and Virginica.")
print("- Virginica tends to have the largest measurements among all three species.")

# Task 3: Data Visualization

# 1. Line Chart (Trend example: cumulative petal length over index)
plt.figure(figsize=(8,5))
df.groupby("species")["petal length (cm)"].cumsum().plot()
plt.title("Cumulative Petal Length Trend by Species")
plt.xlabel("Index")
plt.ylabel("Cumulative Petal Length (cm)")
plt.legend(df["species"].unique())
plt.show()

# 2. Bar Chart (average petal length per species)
plt.figure(figsize=(6,4))
sns.barplot(x="species", y="petal length (cm)", data=df, ci=None)
plt.title("Average Petal Length by Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# 3. Histogram (distribution of sepal length)
plt.figure(figsize=(6,4))
plt.hist(df["sepal length (cm)"], bins=20, color="skyblue", edgecolor="black")
plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot (sepal length vs petal length)
plt.figure(figsize=(7,5))
sns.scatterplot(x="sepal length (cm)", y="petal length (cm)", hue="species", data=df)
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()

# Findings & Observations
print("\nKey Findings:")
print("1. The dataset contains 3 species of Iris: Setosa, Versicolor, and Virginica.")
print("2. Setosa is clearly distinguishable from the others due to its small petal sizes.")
print("3. Versicolor and Virginica are more similar but Virginica tends to have larger dimensions overall.")
print("4. Visualizations reveal clear clusters, which explains why the dataset is popular for classification tasks.")


# In[ ]:




