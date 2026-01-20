#!/usr/bin/env python
# coding: utf-8

import pandas as pd
import click
from sqlalchemy import create_engine
from tqdm.auto import tqdm

dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "lpep_pickup_datetime",    # Changed from tpep to lpep for green taxi
    "lpep_dropoff_datetime"     # Changed from tpep to lpep for green taxi
]


@click.command()
@click.option('--pg-user', default='root', help='PostgreSQL username')
@click.option('--pg-password', default='root', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg-database', default='ny_taxi', help='PostgreSQL database')
@click.option('--year', default=2025, type=int, help='Year of data')
@click.option('--month', default=11, type=int, help='Month of data')
@click.option('--target-table', default='green_taxi_data', help='Target table name')
@click.option('--chunksize', default=100000, type=int, help='Chunk size for inserting data')
def run(pg_user, pg_password, pg_host, pg_port, pg_database, year, month, target_table, chunksize):

    prefix = 'https://d37ci6vzurychx.cloudfront.net/trip-data'
    url = f'{prefix}/green_tripdata_{year}-{month:02d}.parquet'

    print(f"Downloading data from: {url}")
    
    engine = create_engine(f'postgresql://{pg_user}:{pg_password}@{pg_host}:{pg_port}/{pg_database}')

    # Read entire parquet file (parquet doesn't support chunked reading)
    print("Reading parquet file...")
    df = pd.read_parquet(url)
    
    print(f"Loaded {len(df)} rows")
    print(f"Columns: {df.columns.tolist()}")

    # ========== デバッグ情報を追加 ==========
    print("\n" + "="*60)
    print("=== DEBUG INFO ===")
    print("="*60)
    print(f"DataFrame shape: {df.shape}")
    print(f"DataFrame columns: {list(df.columns)}")
    
    # 日付範囲をチェック
    if 'lpep_pickup_datetime' in df.columns:
        print(f"\n✅ GREEN TAXI (lpep) columns found!")
        print(f"Date range (lpep_pickup): {df['lpep_pickup_datetime'].min()} to {df['lpep_pickup_datetime'].max()}")
    if 'tpep_pickup_datetime' in df.columns:
        print(f"\n⚠️  YELLOW TAXI (tpep) columns found!")
        print(f"Date range (tpep_pickup): {df['tpep_pickup_datetime'].min()} to {df['tpep_pickup_datetime'].max()}")
    
    # データ型を表示
    print(f"\nData types:")
    print(df.dtypes)
    
    # 最初の行を表示
    print(f"\n🔍 First row of data:")
    print(df.iloc[0])
    print("="*60 + "\n")
    # ========================================

    # Create table with schema first
    print("Creating table schema...")
    df.head(n=0).to_sql(
        name=target_table,
        con=engine,
        if_exists='replace',
        index=False
    )

    # Insert data in chunks
    print("Inserting data in chunks...")
    total_rows = len(df)
    num_chunks = (total_rows // chunksize) + 1
    
    for i in tqdm(range(0, total_rows, chunksize), total=num_chunks):
        df_chunk = df.iloc[i:i+chunksize]
        df_chunk.to_sql(
            name=target_table,
            con=engine,
            if_exists='append',
            index=False
        )
    
    print(f"\n✅ Successfully inserted {total_rows} rows into {target_table}")
    
    # 挿入後の確認
    print("\n" + "="*60)
    print("=== VERIFICATION ===")
    print("="*60)
    verification_query = f"SELECT COUNT(*) as count FROM {target_table}"
    result = pd.read_sql(verification_query, engine)
    print(f"Rows in database table '{target_table}': {result.iloc[0, 0]}")
    print("="*60)

if __name__ == '__main__':
    run()