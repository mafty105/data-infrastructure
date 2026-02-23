import io

import pandas as pd
from azure.identity import DefaultAzureCredential
from azure.storage.filedatalake import DataLakeServiceClient

from .config import DestinationConfig


def load_table(
    config: DestinationConfig, schema: str, table: str, df: pd.DataFrame
) -> None:
    """DataFrame を Parquet として OneLake (Fabric Lakehouse) にアップロードする"""
    credential = DefaultAzureCredential()
    service_client = DataLakeServiceClient(
        account_url=config.account_url, credential=credential
    )

    file_system_client = service_client.get_file_system_client(config.workspace)
    file_name = f"{config.lakehouse}/Tables/{schema}_{table}/{schema}_{table}.parquet"
    file_client = file_system_client.get_file_client(file_name)

    buffer = io.BytesIO()
    df.to_parquet(buffer, index=False, engine="pyarrow")
    buffer.seek(0)

    file_client.upload_data(buffer, overwrite=True)
    print(f"  Loaded {schema}.{table}: {len(df)} rows -> {file_name}")
