from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *


data = [
    (100, "John", 111, 4000),
    (200, "Sam", 222, 6000),
    (300, "Mike", 111, 3000),
    (400, "Sara", 333, 7000),
    (500, "David", 222, 5000),
    (500, "David", 222, 5000)
]

columns = ["EmpID", "EmpName", "DepartmentID", "Salary"]

dataSchema = StructType([
    StructField("Id",IntegerType(),True),
    StructField("EmpName", StringType(), True),
    StructField("DepartmentID", IntegerType(), True),
    StructField("Salary", IntegerType(), True)
])

spark = SparkSession.builder.appName("basic-dataframe").getOrCreate()

df = spark.createDataFrame(data,dataSchema)
df.show()

df_emp_sal = df.select("EmpName","Salary")
df_emp_sal.show()

df_sal = df.filter(col("salary")> 5000)
df_sal.show()


df_sal_dep = df.filter(col("DepartmentId") == 111 & col("salary")>= 3000)
df_sal_dep.show()

df_bonus= df.withColumn("bonus",col("salary") * 0.1)
df_bonus.show()

df_drop_dep = df.drop("DepartmentId")
df_drop_dep.show()

df_drop_dup = df.distinct()
df_drop_dup.show()


