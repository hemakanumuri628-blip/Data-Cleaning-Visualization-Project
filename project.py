import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sales_data.csv")

# Print original data
print("Original Data")
print(df)

# Check missing values
print("\nMissing Values")
print(df.isnull().sum())

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())

df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Boxplot for outliers
sns.boxplot(x=df["Sales"])
plt.title("Sales Outliers")
plt.show()

# Remove outliers
df = df[df["Sales"] < 50000]

# Print cleaned data
print("\nCleaned Data")
print(df)

# Bar chart
city_sales = df.groupby("City")["Sales"].sum()

city_sales.plot(kind="bar", color="skyblue")

plt.title("City Wise Sales")
plt.xlabel("City")
plt.ylabel("Sales")

plt.show()

# Pie chart
city_sales.plot(kind="pie", autopct="%1.1f%%")

plt.title("Sales Percentage")

plt.ylabel("")

plt.show()

# Save cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned dataset saved successfully!")