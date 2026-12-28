from pyspark.sql import SparkSession
from pyspark.sql.functions import col, current_date, to_date, date_sub
from pyspark.sql.types import StringType, IntegerType, StructType, StructField,DateType

spark = SparkSession.builder.appName("OrderPlacedIn30days").getOrCreate()

ordSchema = StructType([
        StructField("order_id",IntegerType(),True),
        StructField("customer_id", IntegerType(), True),
        StructField("order_date", StringType(), True),
        StructField("order_amount", IntegerType(), True)
    ])


data = [
    (111, 1001, "2026-06-05", 2500),
    (101, 1001, "2024-01-05", 2500),
    (102, 1002, "2024-01-08", 7200),
    (103, 1001, "2024-01-15", 4300),
    (104, 1003, "2024-02-02", 9800),
    (105, 1004, "2024-02-10", 1500),
    (106, 1002, "2024-02-18", 6200),
    (107, 1005, "2024-03-01", 11300),
    (108, 1003, "2024-03-09", 4700),
    (109, 1006, "2024-03-15", 8900),
    (110, 1001, "2024-03-20", 3100),
    (111, 1007, "2024-04-04", 12500),
    (112, 1004, "2024-04-11", 5600),
    (113, 1008, "2024-04-19", 2400),
    (114, 1005, "2024-05-03", 7600),
    (115, 1002, "2024-05-14", 3900),
    (116, 1009, "2024-05-22", 10200),
    (117, 1003, "2024-06-01", 6700),
    (118, 1010, "2024-06-08", 1800),
    (119, 1006, "2024-06-17", 9200),
    (120, 1001, "2024-06-25", 5100)
]

df = spark.createDataFrame(data,ordSchema)
res = (df.withColumn("OrderedDate",to_date(col("order_date"),"yyyy-MM-dd") )
       .filter(col("OrderedDate") >= date_sub(current_date(), 30))
       .select("order_id","customer_id","order_date","order_amount")
       .orderBy(col("order_date").desc())
       )

res.show()