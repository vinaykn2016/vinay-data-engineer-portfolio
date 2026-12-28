from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *


spark = SparkSession.builder.getOrCreate()

data = [
    (101, "Arun",   "IT",      6000, 25),
    (102, "Bharat", "HR",      4500, 30),
    (103, "Charan", "IT",      7500, 28),
    (104, "Deepa",  "Finance", 5000, 35),
    (105, "Esha",   "HR",      4000, 26),
    (106, "Farhan", "IT",      8000, 32),
    (107, "Geetha", "Finance", None, 29),
    (108, "Hari",   "IT",      6000, 27),
    (108, "Hari",   "IT",      6000, 27)
]

columns = ["EmpID", "EmpName", "Department", "Salary", "Age"]

df = spark.createDataFrame(data, columns)

df.select("EmpName","Department","Salary").show()

df.filter(col("Salary") > 5000).show()

df.filter("Department" == "IT" & col("Salary") >= 6000).show()

df.filter("Department" == "HR" | "Department" == "Finace").show()

df.filter(col("Salary") > 5000 & col("Age") < 30).show()

df.withColumn("Bonus",col("Salary") * 0.15).show()

df.withColumn("NewSalary",col("Salary") * 0.10 + col("Salary")).show()

df.withColumn("SalaryCategory",
              when(col("Salary") >= 7000 ,"high"),
              when(col("Salary") >= 5000 & col("Salary") < 7000,"Medium").otherwise("Low")
              ).show()

df.withColumn("Country","India").show()

df.drop("Age").show()

df.filter(col("Salary").isNull).show()

df.filter(col("Salary").isNull).dropna().show()

df.distinct().show()

df.select("EmpId").distinct().show()

df_final = ((df.withColumn("bonus",col("Salary")*0.2)
 .filter("Department" == "IT" & col("Salary") >= 6000 & col("Age") < 30))
 .select("EmpId","EmpName","Salary","Bonus"))
df_final.show()

with cte as(
select customer_id,transaction_date,sum(amount)over(partitionBy customer_id orderBy transaction_date
Rows between unbounded preceeding and current row) as running_total
from table
)
select cte,cte.amt,case when running_total >= 1000 then 'high'
when running_total >= 500 Then 'Medium' else 'Low' end as category
from cte

w = Window.patitionBy("customer_id").orderBy("transaction_date").rowsBetween(Window.preceeding,Window.currentRow)
(df.withColumn("running_total",sum("amount").over(w))
 .withColumn("category",(when("running_total")>= 1000 Then 'high')
             .when("running_total")>=500 Then 'medium').otherwise("low").select(
    "customer_id","transaction_date","amount","running_total",
))

(df.withColumn("Successamount",sum("amount").when(col("Status")== "Success"))
 .withColumn("FailedAmount",sum("amount").when(col("Status")=="Failed"))
.withColumn("SuccessCnt",count("Status").when(col("Status")=="Success"))
.withColumn("FailedCount",count("Status").when(col("Status")=="Failed"))
 .groupby("customerId").agg(sum("amount").alias("totalamount"))
                         )

from concurrent.futures import ThreadPoolExecutor
