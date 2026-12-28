from datetime import date

from pyspark.sql import SparkSession
from pyspark.sql.types import StringType, StructType, StructField, IntegerType, DateType
from pyspark.sql.functions import col, year,to_date,month,date_sub,sum,aggregate
from unicodedata import category

spark = SparkSession.builder.appName("highvaluerecentorder").master("local[*]").getOrCreate()

columns = [ "txn_id","txn_date","amount"]

data = [
    (1, "2024-01-05", 2500),
    (2, "2024-01-12", 7200),
    (3, "2024-01-25", 4300),

    (4, "2024-02-02", 9800),
    (5, "2024-02-10", 1500),
    (6, "2024-02-18", 6200),

    (7, "2024-03-01", 11300),
    (8, "2024-03-09", 4700),
    (9, "2024-03-15", 8900),

    (10, "2024-04-04", 12500),
    (11, "2024-04-11", 5600),
    (12, "2024-04-19", 2400),

    (13, "2024-05-03", 7600),
    (14, "2024-05-14", 3900),
    (15, "2024-05-22", 10200),

    (16, "2024-06-01", 6700),
    (17, "2024-06-08", 1800),
    (18, "2024-06-17", 9200),
    (19, "2024-06-25", 5100),

    (20, "2023-12-10", 4500),
    (21, "2023-12-18", 8200),
    (22, "2023-11-05", 3000)
]

df=spark.createDataFrame(data,columns)
res = (
    df.withColumn("year",year("txn_date"))
    .withColumn("month",month("txn_date"))
    .groupby("year","month")
    .agg(sum("amount")).orderBy(col("year").asc(),col("month").asc())
)
res.show()