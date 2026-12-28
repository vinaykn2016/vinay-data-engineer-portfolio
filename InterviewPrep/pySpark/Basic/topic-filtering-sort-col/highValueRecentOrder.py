from datetime import date

from pyspark.sql import SparkSession
from pyspark.sql.types import StringType, StructType, StructField, IntegerType, DateType
from pyspark.sql.functions import col, year
from unicodedata import category

spark = SparkSession.builder.appName("highvaluerecentorder").master("local[*]").getOrCreate()

columns = [ "order_id", "customer_id", "order_year", "category", "order_amount"]
orderSchema = StructType([
        StructField("order_id",IntegerType()),
        StructField("customer_id", IntegerType()),
        StructField("order_year", DateType()),
        StructField("category", StringType()),
        StructField("order_amount", IntegerType())
])

data = [
        (123,1231,date(2026, 1, 12),"retail",23),
        (245,489,date(2026, 1, 18),"homeimprove",483),
        (489,934,date(2026, 1, 20),"zonal",483),
        (339,8493,date(2026, 1, 21),"ads",4893),
        (489,9483,date(2026, 1, 24),"cosmetic",98),
        (3984,874,date(2026, 1, 25),"retail",879),
        (4903,8933,date(2026, 1, 28),"cyber",389)
]

df = spark.createDataFrame(data,orderSchema)

df1 = df.filter(
        ( col("order_amount")>=2000) &  (year(col("order_year")) >= 2020)
)
df1 = (df1.select("order_id","customer_id","category","order_year","order_amount")
       .orderBy(col("order_amount").desc()))
df1.show()

####SQL Version####
# select order_id,customer_id,category,order_year,order_amount
# from orders t
# where order_amount >=5000
# and order_year >= 2026-01-01
# order by order_amount desc
