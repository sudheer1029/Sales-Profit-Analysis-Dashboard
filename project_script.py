import pandas as pd
import os

# Show working directory
print("\n📂 Working Directory:", os.getcwd())

# File paths
input_file = os.path.join(os.getcwd(), "SampleSuperstore.csv")
output_file = os.path.join(os.getcwd(), "clean_superstore.csv")

# Load dataset
df = pd.read_csv(input_file)

print("\n✅ DATASET LOADED SUCCESSFULLY\n")

# Clean column names
df.columns = df.columns.str.strip()

# Convert date columns if present
date_columns = ['Order Date', 'Ship Date']
for col in date_columns:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')

# Display missing values
print("🔎 Missing Values:\n")
print(df.isnull().sum(), "\n")

# Remove duplicates
df = df.drop_duplicates()

# Fill missing numeric values
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
df[numeric_cols] = df[numeric_cols].fillna(0)

# Fill missing categorical values
categorical_cols = df.select_dtypes(include=['object']).columns
df[categorical_cols] = df[categorical_cols].fillna("Unknown")

print("📊 Dataset Shape After Cleaning:", df.shape)

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\n✅ CLEANED FILE SAVED SUCCESSFULLY")
print("\n📁 FILE LOCATION:\n", output_file)
