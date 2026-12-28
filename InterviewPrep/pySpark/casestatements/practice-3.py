from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("case-bank-income").getOrCreate()
data = [
    (3, 108939),
    (2, 12747),
    (8, 87709),
    (6, 91796)
]
columns = ["account_id", "salary"]

df = spark.createDataFrame(data, columns)
df.withColumn("category",when(col("salary")< 20000,"lowIncome")\
                .when((col("salary") >=20000) & (col("salary") <= 50000) ,"midIncome")\
                .when(col("salary") >=50000,"HighIncome")
                .otherwise("unknown")
              ).groupBy("category").agg(count("category")).show()
