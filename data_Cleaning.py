import pandas as pd

# Load the dataset
df = pd.read_csv("Customer_Data.csv", sep="\t")

# Display first 5 rows
print(df.head())
# Check dataset size
print("\nDataset Shape:")
print(df.shape)

# Check column names
print("\nColumn Names:")
print(df.columns)

# Check dataset information
print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
# Handle missing values
df['Income'] = df['Income'].fillna(df['Income'].median())

# Check missing values again
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
# Check unique values in categorical columns

print("\nEducation Categories:")
print(df['Education'].value_counts())

print("\nMarital Status Categories:")
print(df['Marital_Status'].value_counts())
# Clean Marital Status

df['Marital_Status'] = df['Marital_Status'].replace({
    'Alone': 'Single'
})

print("\nMarital Status After Cleaning:")
print(df['Marital_Status'].value_counts())
# Convert Dt_Customer into datetime format

df['Dt_Customer'] = pd.to_datetime(
    df['Dt_Customer'],
    format='%d-%m-%Y',
    errors='coerce'
)

# Display date column data type
print("\nDate Column Data Type:")
print(df['Dt_Customer'].dtype)

# Display first 5 dates
print("\nConverted Dates:")
print(df['Dt_Customer'].head())
# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

print("\nStandardized Column Names:")
print(df.columns.tolist())
# Check final data types
print("\nFinal Dataset Information:")
df.info()

# Check missing values one final time
print("\nFinal Missing Values:")
print(df.isnull().sum().sum())

# Check duplicate records one final time
print("\nFinal Duplicate Records:")
print(df.duplicated().sum())
# Save the cleaned dataset
df.to_csv("Cleaned_Customer_Data.csv", index=False)

print("\nCleaned dataset saved successfully!")