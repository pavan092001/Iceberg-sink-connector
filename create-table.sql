-- Run this once against the REST catalog (via Spark-SQL or Trino) before
-- starting the connector. The connector writes into an existing table;
-- it does not (and shouldn't, in prod) auto-create it.

CREATE TABLE catalog.db.events (
  id            STRING,
  event_type    STRING,
  payload       STRING,
  source_pod    STRING,
  event_ts      TIMESTAMP,
  ingested_at   TIMESTAMP
)
USING iceberg
PARTITIONED BY (days(event_ts))
TBLPROPERTIES (
  'format-version' = '2',
  'write.target-file-size-bytes' = '134217728',
  'write.parquet.compression-codec' = 'zstd',
  'commit.retry.num-retries' = '4',
  'commit.retry.min-wait-ms' = '100',
  'write.metadata.delete-after-commit.enabled' = 'true',
  'write.metadata.previous-versions-max' = '10'
);
