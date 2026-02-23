select
    InvoiceID as invoice_id,
    CustomerID as customer_id,
    OrderID as order_id,
    ContactPersonID as contact_person_id,
    AccountsPersonID as accounts_person_id,
    SalespersonPersonID as salesperson_id,
    InvoiceDate as invoice_date,
    DeliveryMethodID as delivery_method_id,
    IsCreditNote as is_credit_note,
    Comments as comments,
    LastEditedBy as last_edited_by,
    LastEditedWhen as last_edited_when
from {{ source('wwi_sales', 'Invoices') }}
