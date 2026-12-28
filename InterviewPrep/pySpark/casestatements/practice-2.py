# Write the classification logic based on the string on the other column,
# if value contains restaurent,coffee or cafe ,school make it as classification

from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import *

spark = (SparkSession.builder.appName("case-statement-practice-2")\
         .getOrCreate())

data = [
    (1, "Joe's Diner", "123 Main St", "San Francisco", "CA", "2023-01-15"),
    (2, "The Coffee Corner", "456 Elm St", "San Francisco", "CA", "2023-01-20"),
    (3, "Springfield High School", "789 Oak St", "Springfield", "CA", "2023-01-25"),
    (4, "Bella's Italian Restaurant", "101 Maple Ave", "San Francisco", "CA", "2023-01-30"),
    (5, "Sunshine Cafe", "202 Birch Ln", "Springfield", "CA", "2023-02-05")
]

columns = [
    "business_id",
    "business_name",
    "business_address",
    "business_city",
    "business_state",
    "inspection_date"
]

business_info = spark.createDataFrame(data, columns)

business_info  = business_info.withColumn("classification",when(lower(col("business_name")).contains("restaurant"),"restaurant")\
                         .when(lower(col("buisness_name")).contains("school"),"school")\
                         .when(lower(col("buisness_name")).contains("coffee" or "cafe"),"cafe")
                         .otherwise("others")
                         )
business_info.select("business_name","classification").show()