from dataclasses import dataclass, field
from zoneinfo import ZoneInfo

import pyarrow as pa

# specifies the timezone in which we should run
TIMEZONE = ZoneInfo("UTC")

# how many days should be loaded in case the bucket is empty
LOOKBACK_PERIOD = 15

# todo: load from business configuration
# payment status categorical variables
PAYMENT_STATUS = ["Cancelled", "NotApplicable", "Processed"]

MAX_ROWS_PER_FILE = 250_000
MAX_ROWS_PER_GROUP = 250_000

RISKDB_BATCH_SIZE_INSERT = 200_000


#####################################
### Columns for Upsert and Insert ###
#####################################

RISKDB_VOLUMES_COLUMNS = [
    "BUYSELL",
    "CLEARINGMEMBER",
    "PRODUCTGROUP",
    "SETTLEMENTMEMBER",
    "TRANSACTION_DATE",
    "TRANSACTION_HOUR",
    "UOM",
    "DELIVERY_DATE",
    "BEGIN_INTERVAL",
    "END_INTERVAL",
    "RUNTIME",
    "VOLUME",
    "SOURCE",
]
RISKDB_VOLUMES_UPDATE_COLS = [
    "RUNTIME",
    "VOLUME",
]


RISKDB_EXPOSURES_COLUMNS = [
    "RUNTIME",
    "CLEARINGMEMBER",
    "SETTLEMENTMEMBER",
    "TRANSACTION_DATE",
    "TRANSACTION_HOUR",
    "PRODUCTGROUP",
    "BUYSELL",
    "CURRENCY",
    "EXPOSURE",
    "SOURCE",
    "PAYMENTDAY",
    "DELIVERY_DATE",
]

RISKDB_EXPOSURES_UPDATE_COLS = [
    "RUNTIME",
    "EXPOSURE",
]

######################
### Output Schemas ###
######################

SCHEMA_SETTLEMENT_INSTRUCTIONS = pa.schema(
    [
        pa.field("BUYSELL", pa.string()),
        pa.field("CLEARINGMEMBER", pa.string()),
        pa.field("CURRENCY", pa.string()),
        pa.field("DELIVERYEND", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("DELIVERYSTART", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("EXTERNALID", pa.string()),
        pa.field("FACT_DATE", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("ID", pa.string()),
        pa.field("INSERTTIMESTAMP", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("NUMBEROFCONTRACTS", pa.decimal128(18, 5)),
        pa.field("PAYMENTDAY", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("PAYMENTSTATUS", pa.string()),
        pa.field("PRODUCTGROUP", pa.string()),
        pa.field("RECORDID", pa.string()),
        pa.field("SETTLEMENTMEMBER", pa.string()),
        pa.field("TIMESTAMP", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("TOTALPAYMENTAMOUNT", pa.decimal128(18, 5)),
        pa.field("TOTALQUANTITY", pa.decimal128(18, 5)),
        pa.field("TRANSACTIONTYPE", pa.string()),
        pa.field("UOM", pa.string()),
        pa.field("SOURCE", pa.string()),
    ]
)

SCHEMA_EXPOSURES_BASE = pa.schema(
    [
        pa.field("CLEARINGMEMBER", pa.string()),
        pa.field("SETTLEMENTMEMBER", pa.string()),
        pa.field("TRANSACTION_DATE", pa.string()),
        pa.field("TRANSACTION_HOUR", pa.int64()),
        pa.field("PRODUCTGROUP", pa.string()),
        pa.field("BUYSELL", pa.string()),
        pa.field("CURRENCY", pa.string()),
        pa.field("EXPOSURE", pa.decimal128(18, 3)),
        pa.field("RUNTIME", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("SOURCE", pa.string()),
        pa.field("PAYMENTDAY", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("DELIVERY_DATE", pa.string()),
    ]
)


SCHEMA_EXPOSURES_HOURLY = pa.schema(
    [
        pa.field("CLEARINGMEMBER", pa.string()),
        pa.field("SETTLEMENTMEMBER", pa.string()),
        pa.field("TRANSACTION_DATE", pa.date32()),
        pa.field("TRANSACTION_HOUR", pa.int64()),
        pa.field("PRODUCTGROUP", pa.string()),
        pa.field("BUYSELL", pa.string()),
        pa.field("CURRENCY", pa.string()),
        pa.field("EXPOSURE", pa.decimal128(18, 3)),
        pa.field("RUNTIME", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("SOURCE", pa.string()),
    ]
)


SCHEMA_EXPOSURES_HOURLY_PD = pa.schema(
    [
        pa.field("CLEARINGMEMBER", pa.string()),
        pa.field("SETTLEMENTMEMBER", pa.string()),
        pa.field("TRANSACTION_DATE", pa.date32()),
        pa.field("TRANSACTION_HOUR", pa.int64()),
        pa.field("PAYMENTDAY", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("PRODUCTGROUP", pa.string()),
        pa.field("BUYSELL", pa.string()),
        pa.field("CURRENCY", pa.string()),
        pa.field("EXPOSURE", pa.decimal128(18, 3)),
        pa.field("RUNTIME", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("SOURCE", pa.string()),
    ]
)


SCHEMA_EXPOSURES_DD = pa.schema(
    [
        pa.field("CLEARINGMEMBER", pa.string()),
        pa.field("SETTLEMENTMEMBER", pa.string()),
        pa.field("PRODUCTGROUP", pa.string()),
        pa.field("BUYSELL", pa.string()),
        pa.field("CURRENCY", pa.string()),
        pa.field("DELIVERY_DATE", pa.date32()),
        pa.field("EXPOSURE", pa.decimal128(18, 3)),
        pa.field("RUNTIME", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("SOURCE", pa.string()),
    ]
)


SCHEMA_VOLUMES_BASE = pa.schema(
    [
        pa.field("BUYSELL", pa.string()),
        pa.field("CLEARINGMEMBER", pa.string()),
        pa.field("PRODUCTGROUP", pa.string()),
        pa.field("SETTLEMENTMEMBER", pa.string()),
        pa.field("TRANSACTION_DATE", pa.string()),
        pa.field("TRANSACTION_HOUR", pa.string()),
        pa.field("UOM", pa.string()),
        pa.field("DELIVERY_DATE", pa.string()),
        pa.field("BEGIN_INTERVAL", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("END_INTERVAL", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("VOLUME", pa.decimal128(18, 3)),
        pa.field("RUNTIME", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("SOURCE", pa.string()),
    ]
)


SCHEMA_VOLUMES_SRC = pa.schema(
    [
        pa.field("CLEARINGMEMBER", pa.string()),
        pa.field("SETTLEMENTMEMBER", pa.string()),
        pa.field("PRODUCTGROUP", pa.string()),
        pa.field("BUYSELL", pa.string()),
        pa.field("UOM", pa.string()),
        pa.field("BEGIN_INTERVAL", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("END_INTERVAL", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("VOLUME", pa.decimal128(18, 3)),
        pa.field("RUNTIME", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("SOURCE", pa.string()),
    ]
)

# include the partition column!
SCHEMA_VOLUMES_DST = pa.schema(
    [
        pa.field("CLEARINGMEMBER", pa.string()),
        pa.field("SETTLEMENTMEMBER", pa.string()),
        pa.field("PRODUCTGROUP", pa.string()),
        pa.field("BUYSELL", pa.string()),
        pa.field("UOM", pa.string()),
        pa.field("BEGIN_INTERVAL", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("END_INTERVAL", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("VOLUME", pa.decimal128(18, 3)),
        pa.field("RUNTIME", pa.timestamp("ms", tz=TIMEZONE)),
        pa.field("SOURCE", pa.string()),
        pa.field("BEGIN_INTERVAL_DATE", pa.date32()),
    ]
)


@dataclass(frozen=True)
class ColumnTransformation:
    """Specification for transforming a column from source to target schema."""

    source_column_name: str
    target_column_name: str
    target_type: pa.DataType


@dataclass(frozen=True)
class OutputUnification:
    """Write unification for outputs.

    This dataclass unifies the linkage between the RiskDB tables, parquet files, and required schemas.

    Parameters
    ----------
    riskdb_table_name : str
        Name of the target table in RiskDB.
    parquet_path : str
        GCS path prefix under which output Parquet files are written.
    columns : tuple[str, ...]
        Ordered column names used for INSERT / UPSERT operations.
    schema_source : pa.Schema
        PyArrow schema describing the expected column types from source
    schema_target : pa.Schema
        PyArrow schema describing the expected column types in the target
    partition_column : str
        Column used to scope delete or replace operations by partition.
    riskdb_view_name : str, optional
        Name of the associated view in RiskDB, if any. Defaults to ``None``.
    update_cols : list[str], optional
        Subset of columns to refresh on duplicate-key conflict
        (``ON DUPLICATE KEY UPDATE``). Must be empty for insert-only tables.
    """

    riskdb_table_name: str
    parquet_path: str
    columns: list[str]
    schema_source: pa.Schema
    schema_target: pa.Schema
    partition_column_information: ColumnTransformation
    riskdb_view_name: str | None = None
    update_cols: list[str] = field(default_factory=list)

    @property
    def timestamp_columns(self) -> tuple[str, ...]:
        """Names of timezone-aware timestamp columns in the target schema.

        These columns must have their timezone offset stripped before ingestion
        into MySQL ``TIMESTAMP`` columns, which reject the offset suffix.
        """
        return tuple(f.name for f in self.schema_target if pa.types.is_timestamp(f.type) and f.type.tz is not None)


###########################################################
### Table Specifications for Base and Historized Tables ###
###########################################################

EXPOSURES_PARTITION_INFORMATION = ColumnTransformation(
    source_column_name="TRANSACTION_DATE",
    target_column_name="TRANSACTION_DATE",
    target_type=pa.date32(),
)

EXPOSURES_BASE_MR = OutputUnification(
    riskdb_table_name="exposures_base_mr",
    parquet_path="/exposures_base_mr",
    columns=RISKDB_EXPOSURES_COLUMNS,
    update_cols=RISKDB_EXPOSURES_UPDATE_COLS,
    schema_source=SCHEMA_EXPOSURES_BASE,
    schema_target=SCHEMA_EXPOSURES_BASE,
    partition_column_information=EXPOSURES_PARTITION_INFORMATION,
)

EXPOSURES_BASE_HISTORIZED = OutputUnification(
    riskdb_table_name="exposures_base_historized",
    parquet_path="/exposures_base_historized",
    columns=RISKDB_EXPOSURES_COLUMNS,
    schema_source=SCHEMA_EXPOSURES_BASE,
    schema_target=SCHEMA_EXPOSURES_BASE,
    partition_column_information=EXPOSURES_PARTITION_INFORMATION,
)

VOLUMES_BASE_MR = OutputUnification(
    riskdb_table_name="volumes_base_mr",
    parquet_path="/volumes_base_mr",
    columns=RISKDB_VOLUMES_COLUMNS,
    update_cols=RISKDB_VOLUMES_UPDATE_COLS,
    schema_source=SCHEMA_VOLUMES_BASE,
    schema_target=SCHEMA_VOLUMES_BASE,
    partition_column_information=EXPOSURES_PARTITION_INFORMATION,
)

VOLUMES_BASE_HISTORIZED = OutputUnification(
    riskdb_table_name="volumes_base_historized",
    parquet_path="/volumes_base_historized",
    columns=RISKDB_VOLUMES_COLUMNS,
    schema_source=SCHEMA_VOLUMES_BASE,
    schema_target=SCHEMA_VOLUMES_BASE,
    partition_column_information=EXPOSURES_PARTITION_INFORMATION,
)


#########################################################
### Table Specifications for Output-Historized Tables ###
#########################################################

EXPOSURES_DD_PARTITION_INFORMATION = ColumnTransformation(
    source_column_name="DELIVERY_DATE",
    target_column_name="DELIVERY_DATE",
    target_type=pa.date32(),
)

EXPOSURES_DELIVERY_DAY = OutputUnification(
    riskdb_table_name="exposures_deliveryday",
    parquet_path="/exposures_deliveryday",
    columns=SCHEMA_EXPOSURES_DD.names,
    schema_source=SCHEMA_EXPOSURES_DD,
    schema_target=SCHEMA_EXPOSURES_DD,
    partition_column_information=EXPOSURES_DD_PARTITION_INFORMATION,
    riskdb_view_name="ers_v_exposures_dd_mr",
)

EXPOSURES_HOURLY = OutputUnification(
    riskdb_table_name="exposures_hourly",
    parquet_path="/exposures_hourly",
    columns=SCHEMA_EXPOSURES_HOURLY.names,
    schema_source=SCHEMA_EXPOSURES_HOURLY,
    schema_target=SCHEMA_EXPOSURES_HOURLY,
    partition_column_information=EXPOSURES_PARTITION_INFORMATION,
    riskdb_view_name="ers_v_exposures_hourly_mr",
)

EXPOSURES_HOURLY_PD = OutputUnification(
    riskdb_table_name="exposures_hourly_pd",
    parquet_path="/exposures_hourly_pd",
    columns=SCHEMA_EXPOSURES_HOURLY_PD.names,
    schema_source=SCHEMA_EXPOSURES_HOURLY_PD,
    schema_target=SCHEMA_EXPOSURES_HOURLY_PD,
    partition_column_information=EXPOSURES_PARTITION_INFORMATION,
    riskdb_view_name="ers_v_exposures_hourly_pd_mr",
)

VOLUMES_PARTITION_INFORMATION = ColumnTransformation(
    source_column_name="BEGIN_INTERVAL",
    target_column_name="BEGIN_INTERVAL_DATE",
    target_type=pa.date32(),
)

VOLUMES_HOURLY = OutputUnification(
    riskdb_table_name="volumes_hourly",
    parquet_path="/volumes_hourly",
    columns=SCHEMA_VOLUMES_DST.names,
    schema_source=SCHEMA_VOLUMES_SRC,
    schema_target=SCHEMA_VOLUMES_DST,
    partition_column_information=VOLUMES_PARTITION_INFORMATION,
    riskdb_view_name="ers_v_volumes_hourly_mr",
)

VOLUMES_15MIN = OutputUnification(
    riskdb_table_name="volumes_15min",
    parquet_path="/volumes_15min",
    columns=SCHEMA_VOLUMES_DST.names,
    schema_source=SCHEMA_VOLUMES_SRC,
    schema_target=SCHEMA_VOLUMES_DST,
    partition_column_information=VOLUMES_PARTITION_INFORMATION,
    riskdb_view_name="ers_v_volumes_15min_mr",
)
