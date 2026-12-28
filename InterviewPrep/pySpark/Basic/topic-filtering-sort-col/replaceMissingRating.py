
from pyspark.sql import SparkSession
from pyspark.sql.types import StringType, StructType, StructField, IntegerType, DateType
from pyspark.sql.functions import col, year,to_date,month,date_sub,sum,aggregate,dense_rank,count
from pyspark.sql.window import Window

spark = ((SparkSession.builder.appName("highestPaidEmp").master("local[*]")
         .config("spark.sql.shuffle.partitions", "4"))
         .getOrCreate())

reviewSchema = ["review_id", "product_id", "customer_id", "rating", "review_date","flag"]
reviewData = [
    (1, 101, "C001", None, "2024-01-05",None),
    (2, 101, "C002", 4, "2024-01-10",None),
    (3, 101, "C003", None, "2024-02-12"),
    (4, 102, "C004", 3, "2024-01-15"),
    (5, 102, "C005", None, "2024-02-18"),
    (6, 102, "C006", 2, "2024-03-20"),
    (7, 103, "C007", 5, "2024-01-25"),
    (8, 103, "C008", None, "2024-02-28"),
    (9, 103, "C009", 4, "2024-03-05"),
]

df = spark.createDataFrame(reviewData,reviewSchema)
df.fillna({"rating":0,"flag":True}).show()
