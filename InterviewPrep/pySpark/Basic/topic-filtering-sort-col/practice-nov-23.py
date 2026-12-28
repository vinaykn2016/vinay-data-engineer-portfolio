#import faker
from Tools.scripts.dutree import display
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Sum of salary").getOrCreate()

empschema = StructType([
    StructField("Name",StringType()),
    StructField("Email",StringType()),
    StructField("Salary",IntegerType())
])

data = [
    ("vinay","vina@123.com",30000),
    ("krs","krs@123.com",45000),
    ("sria","sria@123.com",70030),
    ("ganea","ganea@123.com",78279),
    ("sub","sub@123.com",87893)
]

df = spark.createDataFrame(data,empschema)
df.agg(sum("Salary").alias("total salary")).show()

# 2Task - Identify rows containing non-numeric values in the "Quantity" column, if any.

Schema2 = StructType([
    StructField("ProductCode", StringType(), True),
    StructField("Quantity", StringType(), True),
    StructField("UnitPrice", StringType(), True),
    StructField("CustomerID", StringType(), True),
])

data2 = [
  ("P001", 5, 20.0, "C001"),
  ("P002", 3, 15.5, "C002"),
  ("P003", 10, 5.99, "C003"),
  ("P004", 2, 50.0, "C001"),
  ("P005", "eight", 12.75, "C002"),
]

df2 = spark.createDataFrame(data2,Schema2)
df2.show()
# df2.filter(col("Quantity").rlike('^[a-zA-Z]+$')).show()
df2.filter(col("Quantity").cast("string").rlike('^[a-zA-Z]+$')).show()
df2.filter(col("Quantity").cast("string").rlike('^[0-9]+$')).show()


