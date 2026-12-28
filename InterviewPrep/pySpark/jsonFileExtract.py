from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import *
from datetime import datetime, timedelta
import json

spark = SparkSession.builder.appName("json extract").getOrCreate()


salesschema = StructType([
    StructField("customer_id",StringType()),
    StructField("customer_name",StringType()),
    StructField("product_name",StringType()),
    StructField("order_date",StringType()),
    StructField("product_category",StringType()),
    StructField("product",StringType()),
    StructField("total_price",StringType())
])

sales_df = spark.read.csv("C:/Users/VinayKN/PycharmProjects/de-portfolio/data/input/sales.csv",
                          salesschema,
                          inferSchema=True,
                          multiLine=True,
                          escape="\" ",
                          quote="\"")
sales_df.printSchema()

sales_order_schema = StructType([
    StructField("clicked_items", ArrayType(StringType())),
    StructField("customer_id", StringType()),
    StructField("customer_name", StringType()),
    StructField("number_of_line_items", StringType()),
    StructField("order_datetime", StringType()),
    StructField("order_number", StringType()),
    StructField("ordered_products", ArrayType(MapType(StringType(), StringType()))),
    StructField("promo_info", ArrayType(StringType()))
])

sales_order_raw = spark.read \
    .option("header", True) \
    .option("multiLine", True) \
    .option("escape", "\"") \
    .option("quote", "\"") \
    .option("mode", "PERMISSIVE") \
    .option("corrupted_records", "_corrupt_record") \
    .csv("/Volumes/databricks_simulated_retail_customer_data/v01/source_files/sales_orders.csv")

sales_order_raw.printSchema()





