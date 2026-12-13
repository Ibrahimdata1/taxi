import duckdb

con = duckdb.connect("taxi.duckdb")
con.sql("CREATE OR REPLACE TABLE clean_trips AS SELECT * FROM 'yellow_tripdata_2026-01.parquet' WHERE fare_amount >= 0")
con.sql("""SELECT DAYNAME(tpep_pickup_datetime) AS WEEK_DAY,COUNT(*) AS Total_trips
        ,FORMAT('{:,}',CAST(SUM(fare_amount)/COUNT(DISTINCT CAST(tpep_pickup_datetime AS DATE))AS INT64)) AS FARE_AVG_PER_DAY  FROM clean_trips
        WHERE tpep_pickup_datetime >= '2026-01-01' AND tpep_pickup_datetime < '2026-02-01' 
        GROUP BY WEEK_DAY ORDER BY FARE_AVG_PER_DAY DESC""").show()
con.close()

#analysis taxi