import pandas as pd
df = pd.read_csv("data/raw/sample.csv")

print("1. Table dimensions")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}\n")

print("2. Columns and Datatypes")
print(df.dtypes,"\n")

print("3. Missing Values")
print(df.isnull().sum(), "\n")

print("4. Summary Statistics")
print(df.describe())
