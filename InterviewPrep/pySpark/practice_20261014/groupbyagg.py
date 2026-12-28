from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import SparkSession

data = [
    (101, "Arun",   "IT",      6000),
    (102, "Bharat", "HR",      4500),
    (103, "Charan", "IT",      7500),
    (104, "Deepa",  "Finance", 5000),
    (105, "Esha",   "HR",      4000),
    (106, "Farhan", "IT",      8000),
    (107, "Geetha", "Finance", 5500),
    (108, "Hari",   "IT",      6000),
    (109, "Isha",   "HR",      5000),
    (110, "John",   "Finance", 7000)
]

columns = ["EmpID", "EmpName", "Department", "Salary"]

spark = SparkSession.builder.appName("group-by").getOrCreate()

df = spark.createDataFrame(data,columns)

df.groupby(col("Department")).count().show()

df.groupby(col("Department")).agg(sum(col("Salary"))).show()

df.groupby(col("Department")).agg(avg(col("Salary"))).show()
df.groupby(col("Department")).agg(max(col("Salary"))).show()
df.groupby(col("Department")).agg(min(col("Salary"))).show()

(df.groupby(col("Department"))
 .agg(
    count(col("EmpID")),
    sum(col("Salary")),
    avg(col("Salary")),
    max(col("Salary")),
    min(col("Salary"))
)).show()

df.groupby(col("Department")).agg(avg("Salary").alias("avg_sal")).filter(col("avg_sal") > 5500).show()

df.groupby(col("Department")).agg(count(col("Salary").alias("sal"))).filter(col("sal") > 5000).show()

df.filter(col("Department") == "IT").groupby(col("Department")).agg(sum(col("Salary"))).show()

df.groupby(col("Department")).count().distinct().show()

df.groupby(col("Department")).agg(avg(col("Salary"))).sort(desc(col("Salary"))).limit(1).show()

df.groupby(col("Department")).agg(sum(col("Salary"))).sort(desc(col("Salary"))).limit(1).show()

df.groupby(col("Department")).count(col("EmpId").alias("empcnt")).filter(col("empcnt")>3).show()

df.groupby(col("Department")).count(col("EmpId").alias("empcnt")).filter(col("empcnt")>3).show()

(df.filter(col("Department").isin("IT","Finace"))
.groupby(col("Department")).agg(
    count(col("EmpId")),
    avg(col("Salary")),
    max(col("Salary")),
    min(col("Salary"))
))

df.groupby(col("Department")).agg(
    count(col("EmpId")),
    avg(col("Salary")),
    max(col("Salary")),
    min(col("Salary"))
)

df.groupby(col("Department")).agg(
    count(col("EmpId")),
    sum(col("Salary")),
    avg(col("Salary").alias("avgsal")),
    max(col("Salary"))
).filter(col("avgsal")>=5000).show()







