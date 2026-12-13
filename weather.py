import duckdb
import requests
import pandas as pd

url = "https://archive-api.open-meteo.com/v1/archive?latitude=40.78&longitude=-73.97&start_date=2026-01-20&end_date=2026-01-31&timezone=America/New_York&daily=snowfall_sum"
response = requests.get(url)
data = response.json()

df = pd.DataFrame(data['daily'])
con = duckdb.connect("taxi.duckdb")
con.sql("CREATE OR REPLACE TABLE date_snow AS SELECT CAST(time AS DATE)AS day,snowfall_sum FROM df")
con.sql("""
        SELECT ds.day,ds.snowfall_sum,FORMAT('{:,}',COUNT(*)) AS total_trips_per_day FROM date_snow ds JOIN clean_trips ct\
            ON ds.day = CAST(ct.tpep_pickup_datetime AS DATE)\
        GROUP BY ds.day,ds.snowfall_sum
        ORDER BY ds.day
    """).show()

con.close()