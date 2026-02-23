"""
Wide World Importers EL パイプライン

Azure SQL Database → Parquet → OneLake (Fabric Lakehouse)

Usage:
    python -m wholesale-fabric.collect.main
    python -m wholesale-fabric.collect.main --tables Sales.Orders Sales.Customers
"""

import argparse
import sys

from .config import TABLES, load_destination_config, load_source_config
from .extract import extract_table
from .load import load_table


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="WWI EL Pipeline")
    parser.add_argument(
        "--tables",
        nargs="*",
        help="Schema.Table to process (e.g. Sales.Orders). Defaults to all.",
    )
    parser.add_argument(
        "--extract-only",
        action="store_true",
        help="Extract only (skip load to OneLake)",
    )
    return parser.parse_args(argv)


def resolve_tables(filter_tables: list[str] | None) -> list[dict]:
    if not filter_tables:
        return TABLES

    resolved = []
    for t in filter_tables:
        schema, table = t.split(".")
        resolved.append({"schema": schema, "table": table})
    return resolved


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    tables = resolve_tables(args.tables)

    source_config = load_source_config()
    dest_config = None if args.extract_only else load_destination_config()

    print(f"Processing {len(tables)} tables...")

    for entry in tables:
        schema, table = entry["schema"], entry["table"]
        print(f"\n[{schema}.{table}]")

        df = extract_table(source_config, schema, table)

        if dest_config:
            load_table(dest_config, schema, table, df)

    print("\nDone.")


if __name__ == "__main__":
    main()
