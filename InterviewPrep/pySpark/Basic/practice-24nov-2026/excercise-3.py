from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import SparkSession

spark = (SparkSession.builder
         .appName("count special or hash")
         .master("local[2]")
         .config("spark.sql.shuffle.partitions",4)
         .getOrCreate())

# spark.conf.set("spark.sql.shuffle.partitions",4)
spark.sparkContext.setLogLevel("ERROR")

schema = StructType([
    StructField("Texts",StringType())
])

data = [
    ("Work hard in #silence, let #success make the noise.",),
    ("Be #yourself; everyone else is already taken.",),
    ("The only way to do #greatwork is to #love what you do.",),
    ("#Believe you can and you're #halfway there.",),
    ("The #future belongs to those who #believe in the #beauty of their #dreams.",)
]

df = spark.createDataFrame(data, schema)
df1=df.withColumn("count_quotes",size(split(col("Texts"),'#')) -1)
df1.show()
df2=df.withColumn("count_quotes",split(col("Texts"),'#'))
df2.show(truncate=False)

