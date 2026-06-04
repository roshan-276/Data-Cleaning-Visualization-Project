import pandas as pd
import numpy as np
import io

# 1. Load the raw dataset
raw_csv_data = """Patient_ID,Patient_Age,Gender,Blood_Pressure,Disease_Diagnosed,Treatment_Cost,Admission_Date
P-501,45,Male,120/80,Diabetes,12000,2026-01-15
P-502,195,M,135/85,Diabetes,8500,2026-01-16
P-502,195,M,135/85,Diabetes,8500,2026-01-16
P-503,62,Female,140/90,Hypertention,25000,2026-01-17
P-504,,F,110/70,Flu,1500,2026-01-18
P-505,33,Female,999/999,Flu,2100,
P-506,58,m,150/95,Diabetes,-5000,2026-01-20
P-507,29,Male,115/75,Diabetes,,2026-01-21
P-508,72,Female,145/100,Hypertension,31000,2026-01-22
P-509,51,Male,130/85,Diabtes,14500,2026-01-23"""

df = pd.read_csv(io.StringIO(raw_csv_data))
print("--- RAW HEALTHCARE OVERVIEW ---")
print(df.info())

# 2. Drop duplicates
df = df.drop_duplicates()

# 3. Correct extreme outliers first
# Age 195 is physically impossible. Clip to median age.
median_age = df.loc[df['Patient_Age'] < 120, 'Patient_Age'].median()
df.loc[df['Patient_Age'] >= 120, 'Patient_Age'] = median_age

# Cost of -5000 (negative) is impossible, replace with positive median cost
median_cost = df.loc[df['Treatment_Cost'] > 0, 'Treatment_Cost'].median()
df.loc[df['Treatment_Cost'] <= 0, 'Treatment_Cost'] = median_cost

# 4. Handle Missing numeric entries
# Impute age missing values with median
df['Patient_Age'] = df['Patient_Age'].fillna(median_age)
# Impute treatment cost missing values with median
df['Treatment_Cost'] = df['Treatment_Cost'].fillna(median_cost)

# 5. Fix Inconsistent text records
# Clean Disease strings
disease_map = {
    'Diabetes': 'Diabetes',
    'Diabtes': 'Diabetes',
    'Hypertension': 'Hypertension',
    'Hypertention': 'Hypertension',
    'Flu': 'Flu'
}
df['Disease_Diagnosed'] = df['Disease_Diagnosed'].map(disease_map)

# Standardize Genders
gender_map = {
    'Male': 'Male', 'M': 'Male', 'm': 'Male',
    'Female': 'Female', 'F': 'Female', 'f': 'Female'
}
df['Gender'] = df['Gender'].map(gender_map)

# Handle abnormal Blood Pressure indicators
df.loc[df['Blood_Pressure'] == '999/999', 'Blood_Pressure'] = '120/80'

# Forward fill missing admission dates (as logs are chronological)
df['Admission_Date'] = df['Admission_Date'].ffill()

# 6. Feature Engineering
# Create Age categories
df['Age_Group'] = pd.cut(df['Patient_Age'], bins=[0, 18, 50, 150], labels=['Youth', 'Adult', 'Senior'])

print("\n--- CLEANED HEALTHCARE OVERVIEW ---")
print(df)


# Visualization pipeline companion
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="ticks")
plt.figure(figsize=(14, 10))

# Visual 1: Senior vs Adult comparison in treatment expenses
plt.subplot(2, 2, 1)
sns.boxplot(data=df, x='Age_Group', y='Treatment_Cost', palette='pastel')
plt.title('Treatment Bill Size across Age Groups', fontsize=12)

# Visual 2: Patients Count grouped by Diseases
plt.subplot(2, 2, 2)
sns.countplot(data=df, x='Disease_Diagnosed', palette='colorblind')
plt.title('Patient Load by Diagnosed Disease', fontsize=12)

# Visual 3: Correlation heatmap (Numeric)
plt.subplot(2, 2, 3)
corr = df[['Patient_Age', 'Treatment_Cost']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Patient Age vs Billing Expense Correlation', fontsize=12)

# Visual 4: Cost distribution overall
plt.subplot(2, 2, 4)
sns.histplot(data=df, x='Treatment_Cost', color='green', kde=True)
plt.title('Distribution of Treatment Billing Costs ($)', fontsize=12)

plt.tight_layout()
plt.show()
