import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# load dataset
df = pd.read_csv("expenses.csv")

print("First 5 rows")
print(df.head())

# total expenses
total = df["Amount"].sum()
print("Total Expense:", total)

# expenses by category
category_expense = df.groupby("Category")["Amount"].sum()
print("\nExpense by Category")
print(category_expense)

# bar chart
plt.figure(figsize=(8,5))
sns.barplot(x=category_expense.index, y=category_expense.values)
plt.title("Expenses by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.show()

# pie chart
plt.figure(figsize=(6,6))
plt.pie(category_expense.values, labels=category_expense.index, autopct='%1.1f%%')
plt.title("Expense Distribution")
plt.show()

# daily spending trend
plt.figure(figsize=(8,5))
sns.lineplot(x="Date", y="Amount", data=df)
plt.title("Daily Expense Trend")
plt.xticks(rotation=45)
plt.show()