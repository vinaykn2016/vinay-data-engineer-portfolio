from pyspark.sql import SparkSession
from pyspark.sql.types import StringType, StructType, StructField, IntegerType, DateType
from pyspark.sql.functions import col, year,to_date,month,date_sub,sum,aggregate,dense_rank,count
from pyspark.sql.window import Window

class callspark:

    spark = ((SparkSession.builder.appName("highestPaidEmp").master("local[*]")
             .config("spark.sql.shuffle.partitions", "4"))
             .getOrCreate())

    input("Press Enter to stop Spark...")