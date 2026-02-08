from pyspark.sql import SparkSession, Window
from pyspark.sql.types import *
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("windows").getOrCreate()
data = [
    ("james","sales",3000),
    ("micheal","sales",4600),
    ("robert","hr",4100),
    ("pamela","hr",1000),
    ("pamela", "hr", 1000)

]

sch = ["name","dept","sal"]

df = spark.createDataFrame(data,sch)
df_new = df.distinct()
df_new.show()
window_spec = Window.partitionBy("dept").orderBy(col("sal").desc())
df_1 = df.withColumn("ranked",row_number().over(window_spec))
df_1.show()
