select
    id as user_id,
    first_name,
    last_name,
    email,
    age,
    gender,
    city,
    state,
    country,
    postal_code,
    traffic_source,
    created_at
from {{ source('thelook', 'users') }}
