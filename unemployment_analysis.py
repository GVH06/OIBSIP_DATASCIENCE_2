import pandas as pd
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt
import seaborn as sns

# Load
df = pd.read_csv("data/Unemployment in India.csv")
df.columns = df.columns.str.strip()
df['Date'] = pd.to_datetime(df['Date'].str.strip(), dayfirst=True)
df['Area'] = df['Area'].str.strip()

print(df.head())
print(df.describe())
print(df.isnull().sum())

# Plot 1: Unemployment Rate over Time
plt.figure(figsize=(12, 5))
df.groupby('Date')['Estimated Unemployment Rate (%)'].mean().plot()
plt.title('Unemployment Rate Over Time')
plt.xlabel('Date')
plt.ylabel('Unemployment Rate (%)')
plt.tight_layout()
plt.show()

# Plot 2: Region-wise Unemployment Rate
plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x='Region', y='Estimated Unemployment Rate (%)')
plt.xticks(rotation=90)
plt.title('Region-wise Unemployment Rate')
plt.tight_layout()
plt.show()

# Plot 3: Rural vs Urban
plt.figure(figsize=(6, 5))
sns.boxplot(data=df, x='Area', y='Estimated Unemployment Rate (%)')
plt.title('Rural vs Urban Unemployment Rate')
plt.tight_layout()
plt.show()

import os
os.makedirs("outputs", exist_ok=True)

# Plot 1
plt.figure(figsize=(12, 5))
df.groupby('Date')['Estimated Unemployment Rate (%)'].mean().plot()
plt.title('Unemployment Rate Over Time')
plt.xlabel('Date')
plt.ylabel('Unemployment Rate (%)')
plt.tight_layout()
plt.savefig("outputs/unemployment_over_time.png")
plt.show()

# Plot 2
plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x='Region', y='Estimated Unemployment Rate (%)')
plt.xticks(rotation=90)
plt.title('Region-wise Unemployment Rate')
plt.tight_layout()
plt.savefig("outputs/region_wise.png")
plt.show()

# Plot 3
plt.figure(figsize=(6, 5))
sns.boxplot(data=df, x='Area', y='Estimated Unemployment Rate (%)')
plt.title('Rural vs Urban Unemployment Rate')
plt.tight_layout()
plt.savefig("outputs/rural_vs_urban.png")
plt.show()

print("Plots saved in outputs/ folder")