select
    OrderLineID as order_line_id,
    OrderID as order_id,
    StockItemID as stock_item_id,
    Description as description,
    Quantity as quantity,
    UnitPrice as unit_price,
    TaxRate as tax_rate,
    PickedQuantity as picked_quantity,
    PickingCompletedWhen as picking_completed_when,
    LastEditedBy as last_edited_by,
    LastEditedWhen as last_edited_when
from {{ source('wwi_sales', 'OrderLines') }}
