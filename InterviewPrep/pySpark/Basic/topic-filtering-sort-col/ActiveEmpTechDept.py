from pyspark.sql import SparkSession
from pyspark.sql.functions import col,year
from pyspark.sql.types import StructType, StringType, IntegerType, StructField

from datetime import datetime

spark = SparkSession.builder.appName("ActiveEmpTechDep").master("local[*]").getOrCreate()

empSchema = StructType([
    StructField("emp_id",StringType()),
    StructField("emp_name",StringType()),
    StructField("department",StringType()),
    StructField("salary",IntegerType()),
    StructField("status",StringType()),
    StructField("joining_year",StringType())
])

data = [
        ("123","vina","IT",23000,"Active",2025),
        ("123","kish","Engineering",34099,"Active",2023),
        ("123","asf","Data",290849,"Active",2021),
        ("123","saty","Engineering",39549,"Active",2019),
        ("123","moort","Data",11984,"Active",2023),
        ("123","aye","Engineering",39593,"Active",2021),
        ("123","fjkd","IT",8732,"Active",2020),
        ("123","vinh","Data",9849,"Active",2005)
]

df = spark.createDataFrame(data,empSchema)

df.filter(
    (col("department").isin("Data","Engineering","IT")) &
    (col("status") == "Active")
).select("emp_id","emp_name","department","salary").orderBy(col("salary").desc()).show()