SELECT *
FROM {{source('raw','raw_trips')}}
WHERE fare_amount >= 0