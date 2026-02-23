select
    SupplierID as supplier_id,
    SupplierName as supplier_name,
    SupplierCategoryID as supplier_category_id,
    PrimaryContactPersonID as primary_contact_person_id,
    DeliveryMethodID as delivery_method_id,
    DeliveryCityID as delivery_city_id,
    PostalCityID as postal_city_id,
    PhoneNumber as phone_number,
    FaxNumber as fax_number,
    WebsiteURL as website_url,
    PaymentDays as payment_days,
    LastEditedBy as last_edited_by
from {{ source('wwi_purchasing', 'Suppliers') }}
