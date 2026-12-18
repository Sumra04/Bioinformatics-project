import pandas as pd
df = pd.read_csv("sample.csv")

print("1. Table dimensions")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}\n")
