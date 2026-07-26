import pandas as pd
csv_file = "Data/Sample_Superstore_Cleaned.csv"

df = pd.read_csv(csv_file)
print(df.head())
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())