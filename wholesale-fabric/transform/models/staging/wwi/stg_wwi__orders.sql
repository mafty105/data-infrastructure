select
    OrderID as order_id,
    CustomerID as customer_id,
    SalespersonPersonID as salesperson_id,
    ContactPersonID as contact_person_id,
    OrderDate as order_date,
    ExpectedDeliveryDate as expected_delivery_date,
    IsUndersupplyBackordered as is_undersupply_backordered,
    Comments as comments,
    LastEditedBy as last_edited_by,
    LastEditedWhen as last_edited_when
from {{ source('wwi_sales', 'Orders') }}
