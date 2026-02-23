select
    StockItemID as stock_item_id,
    StockItemName as stock_item_name,
    SupplierID as supplier_id,
    ColorID as color_id,
    UnitPackageID as unit_package_id,
    OuterPackageID as outer_package_id,
    Brand as brand,
    Size as size,
    LeadTimeDays as lead_time_days,
    QuantityPerOuter as quantity_per_outer,
    IsChillerStock as is_chiller_stock,
    TaxRate as tax_rate,
    UnitPrice as unit_price,
    RecommendedRetailPrice as recommended_retail_price,
    TypicalWeightPerUnit as typical_weight_per_unit,
    LastEditedBy as last_edited_by
from {{ source('wwi_warehouse', 'StockItems') }}
