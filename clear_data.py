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
#print the p-values less then 0.05
df_filter = df_clean[df_clean["p_value"] <0.05]
print("Values less then 0.05:\n",df_filter)
