from pyspark.sql.types import *
from pyspark.sql.functions import *
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("exercise-2").getOrCreate()

schema = StructType([
    StructField("ProductCode", StringType(), True),
    StructField("Quantity", StringType(), True),
    StructField("UnitPrice", StringType(), True),
    StructField("CustomerID", StringType(), True),
])

data = [
    ("P001", 5, 20.0, "C001"),
    ("P002", 3, 15.5, "C002"),
    ("P003", 10, 5.99, "C003"),
    ("P004", 2, 50.0, "C001"),
    ("P005", "eight", 12.75, "C002"),
]

df = spark.createDataFrame(data, schema=schema)

df.filter(col("Quantity").rlike('^[0-9]*$')).show()

df.withColumn("Quantity",col("Quantity").cast("int")).select("*").show()
