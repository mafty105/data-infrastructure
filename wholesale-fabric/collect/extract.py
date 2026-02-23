import pandas as pd
import pyodbc

from .config import SourceConfig


def extract_table(config: SourceConfig, schema: str, table: str) -> pd.DataFrame:
    """Azure SQL DB からテーブルデータを抽出する"""
    conn = pyodbc.connect(config.connection_string)
    try:
        query = f"SELECT * FROM [{schema}].[{table}]"
        df = pd.read_sql(query, conn)
        print(f"  Extracted {schema}.{table}: {len(df)} rows")
        return df
    finally:
        conn.close()
