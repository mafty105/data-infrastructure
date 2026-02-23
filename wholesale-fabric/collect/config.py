import os
from dataclasses import dataclass


@dataclass(frozen=True)
class SourceConfig:
    server: str
    database: str
    driver: str = "ODBC Driver 18 for SQL Server"

    @property
    def connection_string(self) -> str:
        return (
            f"Driver={{{self.driver}}};"
            f"Server={self.server};"
            f"Database={self.database};"
            "Authentication=ActiveDirectoryInteractive;"
            "Encrypt=yes;"
            "TrustServerCertificate=no;"
        )


@dataclass(frozen=True)
class DestinationConfig:
    account_name: str
    workspace: str
    lakehouse: str

    @property
    def account_url(self) -> str:
        return f"https://{self.account_name}.dfs.fabric.microsoft.com"


TABLES = [
    {"schema": "Sales", "table": "Orders"},
    {"schema": "Sales", "table": "OrderLines"},
    {"schema": "Sales", "table": "Customers"},
    {"schema": "Sales", "table": "Invoices"},
    {"schema": "Sales", "table": "InvoiceLines"},
    {"schema": "Purchasing", "table": "Suppliers"},
    {"schema": "Purchasing", "table": "PurchaseOrders"},
    {"schema": "Purchasing", "table": "PurchaseOrderLines"},
    {"schema": "Warehouse", "table": "StockItems"},
    {"schema": "Application", "table": "People"},
]


def load_source_config() -> SourceConfig:
    return SourceConfig(
        server=os.environ["SOURCE_SERVER"],
        database=os.environ.get("SOURCE_DATABASE", "WideWorldImporters"),
    )


def load_destination_config() -> DestinationConfig:
    return DestinationConfig(
        account_name=os.environ["ONELAKE_ACCOUNT_NAME"],
        workspace=os.environ["FABRIC_WORKSPACE"],
        lakehouse=os.environ["FABRIC_LAKEHOUSE"],
    )
