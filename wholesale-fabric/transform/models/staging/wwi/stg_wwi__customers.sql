select
    CustomerID as customer_id,
    CustomerName as customer_name,
    CustomerCategoryID as customer_category_id,
    BuyingGroupID as buying_group_id,
    PrimaryContactPersonID as primary_contact_person_id,
    DeliveryMethodID as delivery_method_id,
    DeliveryCityID as delivery_city_id,
    PostalCityID as postal_city_id,
    AccountOpenedDate as account_opened_date,
    StandardDiscountPercentage as standard_discount_percentage,
    IsStatementSent as is_statement_sent,
    IsOnCreditHold as is_on_credit_hold,
    PaymentDays as payment_days,
    PhoneNumber as phone_number,
    FaxNumber as fax_number,
    WebsiteURL as website_url,
    LastEditedBy as last_edited_by
from {{ source('wwi_sales', 'Customers') }}
