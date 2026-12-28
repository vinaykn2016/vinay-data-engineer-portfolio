from datetime import date

# from pyspark.sql import SparkSession
from runSpark import callspark
from pyspark.sql.types import StringType, StructType, StructField, IntegerType, DateType
from pyspark.sql.functions import col, year,to_date,month,date_sub,sum,aggregate,dense_rank,count
from pyspark.sql.window import Window
# spark = ((SparkSession.builder.appName("highestPaidEmp").master("local[*]")
#          .config("spark.sql.shuffle.partitions", "4"))
#          .getOrCreate())

empSchema = StructType(
    [
        StructField("empid",StringType()),
        StructField("emp_name",StringType()),
        StructField("department",StringType()),
        StructField("Salary",IntegerType())
    ]
)

empData = [
    ("E001", "Vinay", "IT", 75000),
    ("E002", "Rahul", "IT", 68000),
    ("E003", "Sneha", "HR", 52000),
    ("E004", "Priya", "HR", 58000),
    ("E005", "Arjun", "Finance", 90000),
    ("E006", "Kiran", "Finance", 85000),
    ("E007", "Meena", "Sales", 62000),
    ("E008", "Ravi", "Sales", 71000),
    ("E009", "Anita", "Marketing", 65000),
    ("E010", "Suresh", "Marketing", 60000)
]

df = callspark.spark.createDataFrame(empData,empSchema)

w = Window.partitionBy(col("department")).orderBy(col("Salary").desc())
res = (
    df.withColumn("rank",dense_rank().over(w))
    .filter(col("rank") <= 2)
    .select("department","empid","emp_name","salary")
    .orderBy(col("department").asc())
)
res.show()
agg = res.groupBy("department").agg(count("empid"),sum("salary"))
agg.show()
# ###sql###
# select department,empid,emp_name,salary
# from
# (
# select department,empid,emp_name,salary,dense_rank() over(partitionBy department order by salary desc) as rnk
# from emp
# ) as x
# where rnk = 1