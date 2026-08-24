from pyiceberg.catalog import load_catalog
from pyiceberg.schema import Schema
from pyiceberg.types import NestedField, StringType, TimestampType
from pyiceberg.partitioning import PartitionSpec, PartitionField
from pyiceberg.transforms import DayTransform

# NOTE: uses Docker service names (iceberg-rest, minio) since this runs
# inside the same docker compose network, not on your Windows host.
catalog = load_catalog(
    "local",
    **{
        "type": "rest",
        "uri": "http://iceberg-rest:8181",
        "warehouse": "s3://warehouse/",
        "s3.endpoint": "http://minio:9000",
        "s3.access-key-id": "admin",
        "s3.secret-access-key": "password123",
        "s3.path-style-access": "true",
    },
)

if ("db",) not in catalog.list_namespaces():
    catalog.create_namespace("db")

table_id = "db.events"

if not catalog.table_exists(table_id):
    schema = Schema(
        NestedField(1, "id", StringType(), required=False),
        NestedField(2, "event_type", StringType(), required=False),
        NestedField(3, "payload", StringType(), required=False),
        NestedField(4, "source_pod", StringType(), required=False),
        NestedField(5, "event_ts", TimestampType(), required=False),
        NestedField(6, "ingested_at", TimestampType(), required=False),
    )
    spec = PartitionSpec(
        PartitionField(source_id=5, field_id=1000, transform=DayTransform(), name="event_ts_day")
    )
    catalog.create_table(table_id, schema=schema, partition_spec=spec)
    print(f"Created table {table_id}")
else:
    print(f"Table {table_id} already exists")

table = catalog.load_table(table_id)

print("\nCurrent snapshots:")
for snap in table.history():
    print(" -", snap)

print("\nRow count + sample rows:")
arrow_table = table.scan().to_arrow()
print(f"Total rows: {arrow_table.num_rows}")
print(arrow_table.slice(max(0, arrow_table.num_rows - 10)))
