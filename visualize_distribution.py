import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
data = pd.read_csv(r"E:\data-visualization\data\population.csv")

# Ensure output directory exists
output_dir = r"E:\data-visualization\output"
os.makedirs(output_dir, exist_ok=True)

# Inspect columns
print(data.columns)

# Bar chart: Distribution of countries by Region
plt.figure(figsize=(10,6))
sns.countplot(y='Region', data=data, order=data['Region'].value_counts().index, palette='viridis')
plt.title('Distribution of Countries by Region')
plt.xlabel('Count')
plt.ylabel('Region')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "countries_by_region.png"))  # Save to output folder
plt.show()

# Bar chart: Distribution of countries by Income Group
plt.figure(figsize=(8,6))
sns.countplot(x='IncomeGroup', data=data, order=data['IncomeGroup'].value_counts().index, palette='pastel')
plt.title('Distribution of Countries by Income Group')
plt.xlabel('Income Group')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "countries_by_income_group.png"))  # Save to output folder
plt.show()
