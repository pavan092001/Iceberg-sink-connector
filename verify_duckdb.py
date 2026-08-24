"""
Verify Iceberg data using DuckDB — no compiler needed, works out of the box on Windows.

Install:
    pip install duckdb

Run:
    python verify_duckdb.py
"""

import duckdb

con = duckdb.connect()

con.execute("INSTALL iceberg;")
con.execute("LOAD iceberg;")
con.execute("INSTALL httpfs;")
con.execute("LOAD httpfs;")

# Point DuckDB's S3 client at MinIO
con.execute("SET s3_endpoint='localhost:9000';")
con.execute("SET s3_access_key_id='admin';")
con.execute("SET s3_secret_access_key='password123';")
con.execute("SET s3_use_ssl=false;")
con.execute("SET s3_url_style='path';")

# Attach the REST catalog
con.execute("""
    ATTACH 'warehouse' AS iceberg_catalog (
        TYPE ICEBERG,
        ENDPOINT 'http://localhost:8181'
    );
""")

print("Namespaces / tables visible via catalog:")
print(con.execute("SHOW ALL TABLES;").fetchdf())

print("\nRow count:")
print(con.execute("SELECT COUNT(*) FROM iceberg_catalog.db.events;").fetchdf())

print("\nLast 10 rows:")
print(con.execute("SELECT * FROM iceberg_catalog.db.events ORDER BY ingested_at DESC LIMIT 10;").fetchdf())
