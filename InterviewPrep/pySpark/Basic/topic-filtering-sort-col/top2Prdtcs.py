from datetime import date

from pyspark.sql import SparkSession
from pyspark.sql.types import StringType, StructType, StructField, IntegerType, DateType
from pyspark.sql.functions import col, year, to_date, month, date_sub, sum, aggregate, dense_rank
from pyspark.sql.window import Window
spark = SparkSession.builder.appName("top2prdcts").master("local[*]").getOrCreate()

salesschema = ["sale_id", "product_id", "product_name", "category", "sale_amount"]
data =  [
    (1, 101, "iPhone 15", "Mobiles", 75000),
    (2, 102, "Samsung S24", "Mobiles", 68000),
    (3, 103, "OnePlus 12", "Mobiles", 52000),
    (4, 104, "Redmi Note 13", "Mobiles", 18000),

    (5, 201, "MacBook Air", "Laptops", 95000),
    (6, 202, "Dell XPS", "Laptops", 110000),
    (7, 203, "HP Pavilion", "Laptops", 62000),
    (8, 204, "Lenovo ThinkPad", "Laptops", 85000),

    (9, 301, "Sony Headphones", "Accessories", 12000),
    (10, 302, "Apple AirPods", "Accessories", 22000),
    (11, 303, "Logitech Mouse", "Accessories", 2500),
    (12, 304, "Samsung Charger", "Accessories", 1800),

    (13, 401, "LG TV", "Electronics", 58000),
    (14, 402, "Sony TV", "Electronics", 72000),
    (15, 403, "Samsung TV", "Electronics", 65000),
    (16, 404, "Mi TV", "Electronics", 32000),

    (17, 501, "Nike Shoes", "Fashion", 7000),
    (18, 502, "Adidas Shoes", "Fashion", 6500),
    (19, 503, "Puma T-Shirt", "Fashion", 1800),
    (20, 504, "Levis Jeans", "Fashion", 3500)
]

df= spark.createDataFrame(data,salesschema)

w = Window.partitionBy(col("category")).orderBy(col("sale_amount").desc())
res = (
    df.withColumn("rank",dense_rank().over(w))
    .filter(col("rank") <= 2)
    .withColumnRenamed("sale_amount","total_sales")
    .orderBy(col("category").asc(),col("rank").asc())
    .select("category","product_id","product_name","total_sales","rank")
)
res.show()