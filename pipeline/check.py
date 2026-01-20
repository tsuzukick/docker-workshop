import pandas as pd

# Check the actual data from the URL
url = 'https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet'
df = pd.read_parquet(url)

print(f"Total rows: {len(df)}")
print(f"\nColumns: {df.columns.tolist()}")
print(f"\nDate range:")
if 'lpep_pickup_datetime' in df.columns:
    print(f"  Min: {df['lpep_pickup_datetime'].min()}")
    print(f"  Max: {df['lpep_pickup_datetime'].max()}")
elif 'tpep_pickup_datetime' in df.columns:
    print(f"  Min: {df['tpep_pickup_datetime'].min()}")
    print(f"  Max: {df['tpep_pickup_datetime'].max()}")

print(f"\nFirst 3 rows:")
print(df.head(3))