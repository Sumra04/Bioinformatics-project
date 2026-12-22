import pandas as pd
df = pd.read_csv("sample.csv")
#print raw no. of rows (actual no. of rows ignoring header
print(f"Raw rows before cleaning: {len(df)}")
#Convert data (p-vlaue) into float
df["p_value"] = pd.to_numeric(df["p_value"], errors="coerce")
print(df.dtypes,"\n")
#drop the missing values
df_clean = df.dropna()
print(f"Rows after droping missing values: {len(df_clean)}")

print(df_clean)
