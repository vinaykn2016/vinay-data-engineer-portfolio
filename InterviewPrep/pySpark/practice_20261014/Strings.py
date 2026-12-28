from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import SparkSession

data = [
    (101, "  Arun Kumar  ", "arun.kumar@gmail.com",    "9876543210", "Bangalore-Karnataka"),
    (102, "Bharat Singh",   "bharat@yahoo.com",        "8765432109", "Mumbai-Maharashtra"),
    (103, "Charan Rao",     "charan.rao@outlook.com",  "7654321098", "Hyderabad-Telangana"),
    (104, "  Deepa Shah",   "deepa@gmail.com",         "6543210987", "Pune-Maharashtra"),
    (105, "Esha Patel  ",   "esha.patel@gmail.com",    "5432109876", "Ahmedabad-Gujarat")
]

columns = [
    "EmpID",
    "FullName",
    "Email",
    "Phone",
    "Location"
]

spark = SparkSession.builder.appName("String").getOrCreate()

df = spark.createDataFrame(data, columns)

df.show(truncate=False)

df.withColumn("cleanname",trim(col("FullName"))).show()
df.withColumn("upp",upper(col("FullName"))).show()
df.withColumn("firs last name",split(col("FullName"," "))).show()
df.withColumn("domain",regexp_extract(col("Email"), "@",2 )).show()
df.withColumn("Email Usr",regexp_extract(col("Email"), "@",1 )).show()
df.withColumn("city state",split(col("Location","-"))).show()
df.withColumn("mask",expr("concat(repeat('X', length(phone_no)-4), right(phone_no,4))")).show()
df.withColumn("replacedomain",regexp_replace(col("Email"), "@gmail.com","@company.com" )).show()
df.withColumn("display",concat(col("FullName"),lit("-"),col("Email"))).show()
df.withColumn("numbers",regexp_replace("Value","^[0-9]","")).show()

