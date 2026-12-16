import duckdb

con = duckdb.connect("taxi.duckdb")
con.sql("CREATE OR REPLACE TABLE raw_trips AS SELECT * FROM 'yellow_tripdata_2026-01.parquet'")
con.sql("CREATE OR REPLACE TABLE clean_trips AS SELECT * FROM 'yellow_tripdata_2026-01.parquet' WHERE fare_amount >= 0")
con.sql("""SELECT DAYNAME(tpep_pickup_datetime) AS WEEK_DAY,COUNT(*) AS Total_trips
        ,FORMAT('{:,}',CAST(SUM(fare_amount)/COUNT(DISTINCT CAST(tpep_pickup_datetime AS DATE))AS INT64)) AS FARE_AVG_PER_DAY  FROM clean_trips
        WHERE tpep_pickup_datetime >= '2026-01-01' AND tpep_pickup_datetime < '2026-02-01' 
        GROUP BY WEEK_DAY ORDER BY FARE_AVG_PER_DAY DESC""").show()
con.sql("""
COPY    (SELECT *,CAST(tpep_pickup_datetime AS DATE) AS pickup_date
        FROM clean_trips
        WHERE CAST(tpep_pickup_datetime AS DATE) >= '2026-01-01' AND CAST(tpep_pickup_datetime AS DATE) < '2026-02-01'\
        ) TO 'trips_day' (FORMAT parquet,PARTITION_BY (pickup_date),OVERWRITE_OR_IGNORE)
        """
        )
con.sql("SELECT MIN(PULocationID) AS lowest_zone FROM read_parquet('trips_day/pickup_date=2026-01-15/*.parquet')\
        LIMIT 10").show()
con.sql("SELECT row_group_id,stats_min,stats_max FROM parquet_metadata('trips_day/pickup_date=2026-01-15/*.parquet')\
        WHERE path_in_schema = 'PULocationID'").show()
con.close()

#analysis taxi