import os
import duckdb

# Get the directory of the script
folder_path = os.path.dirname(os.path.abspath(__file__))

# Get all CSV files in the script's directory
csv_files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]

# Process each CSV file
for csv_file in csv_files:
    csv_path = os.path.join(folder_path, csv_file)
    parquet_path = os.path.join(folder_path, csv_file.replace('.csv', '.parquet'))
    
    print(f"Converting {csv_file} to Parquet v2...")

    # Count rows first
    result = duckdb.query(f"""
        SELECT COUNT(*) AS row_count
        FROM read_csv_auto('{csv_path}', ignore_errors=true)
    """).fetchone()
    print(f"  → {result[0]} rows found")

    # Read CSV using DuckDB and save as Parquet v2
    duckdb.query(f"""
        COPY (SELECT * FROM read_csv_auto('{csv_path}', ignore_errors=true)) 
        TO '{parquet_path}' (FORMAT 'parquet', COMPRESSION 'snappy', PARQUET_VERSION 'V2')
    """)

print("Conversion to Parquet v2 completed!")
