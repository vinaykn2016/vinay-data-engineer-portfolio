from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("window-practice").getOrCreate()

data = [
    (101, "Arun",   "IT",      6000),
    (102, "Bharat", "HR",      4500),
    (103, "Charan", "IT",      7500),
    (104, "Deepa",  "Finance", 5000),
    (105, "Esha",   "HR",      5000),
    (106, "Farhan", "IT",      8000),
    (107, "Geetha", "Finance", 7000),
    (108, "Hari",   "IT",      6000),
    (109, "Isha",   "HR",      5000),
    (110, "John",   "Finance", 7000)
]

columns = ["EmpID", "EmpName", "Department", "Salary"]

df = spark.createDataFrame(data, columns)



##Part-A Ranking

# select department,empname,salary,row_number() over(partition By department order by salary desc) as rn
# from emp

w = Window.partitionBy(col("Department")).orderBy(col("Salary").desc())

df.withColumn("rnk",row_number().over(w)).show()

##Rank

# select department,empname,salary,rank()over(partition By department order by salary desc) as rnk from emp

w = Window.partitionBy(col("Department")).orderBy(col("Salary").desc())
df.withColumn("rnk",rank().over(w)).show()


w = Window.partitionBy(col("Department")).orderBy(col("Salary").desc())
df.withColumn("rnk",dense_rank().over(w)).show()

##Highest paid per department
#
# select * from (
# select department,empname,salary,dense_rank() over(partition By department order by salary desc) as rnk
# from emp
# ) as x
# where x.rnk == 1

w = Window.partitionBy(col("Department")).orderBy(col("Salary").desc(),col("EmpId").asc())
df.withColumn("rnk",dense_rank().over(w)).filter(col("rnk") == 1).select("EmpId","EmpName","Department","Salary").show()

##Top 2


w = Window.partitionBy(col("Department")).orderBy(col("Salary").desc())
df.withColumn("rnk",row_number().over(w)).filter(col("rnk").isin(1,2)).select("EmpId","EmpName","Department","Salary").show()


## TOp 2 distinct

w = Window.partitionBy(col("Department")).orderBy(col("Salary").desc())
df.withColumn("rnk",dense_rank().over(w)).filter(col("rnk").isin(1,2)).select("EmpId","EmpName","Department","Salary").distinct().show()

duplicate_data = [
    (101, "Arun",   "IT", 5000, "2026-01-01"),
    (101, "Arun",   "IT", 6000, "2026-03-01"),
    (101, "Arun",   "IT", 7000, "2026-06-01"),
    (102, "Bharat", "HR", 4000, "2026-02-01"),
    (102, "Bharat", "HR", 4500, "2026-05-01"),
    (103, "Charan", "IT", 7500, "2026-04-01")
]

columns = [
    "EmpID",
    "EmpName",
    "Department",
    "Salary",
    "UpdatedDate"
]

dup_df = spark.createDataFrame(duplicate_data, columns)

dup_df = dup_df.withColumn(
    "UpdatedDate",
    to_date("UpdatedDate")
)

dup_df.show()
#
# select * from (
# select empid,row_number() over(partition By updatedDate desc) as row_num
# from emp
# ) as x
# where x.row_num == 1

w = Window.partitionBy(col("EmpId")).orderBy(col("UpdatedDate").desc())
df.withColumn("rnk",row_number().over(w)).filter(col("rnk")== 1).show()

w = Window.partitionBy(col("EmpId")).orderBy(col("UpdatedDate").desc())
df.withColumn("rnk",row_number().over(w)).filter(col("rnk")== 1).show()

transactions = [
    (1, "2026-01-01", 100),
    (1, "2026-01-05", 150),
    (1, "2026-01-10", 120),
    (2, "2026-01-02", 200),
    (2, "2026-01-08", 250),
    (2, "2026-01-15", 300)
]
columns = [
    "CustomerID",
    "TransactionDate",
    "Amount"
]
txn_df = spark.createDataFrame(transactions, columns)
txn_df = txn_df.withColumn(
    "TransactionDate",
    to_date("TransactionDate")
)
txn_df.show()


# select customerid,date,amount,
# lag(amount,1) over(order by salary ) as prev_sal,
# lead(amount,1) over(order by salary ) as next_sal
# from emp;

w = Window.orderBy(col("Salary"))

(df.withColumn("prev_amnt",lag(col("Amount")).over(w))
 .withColumn("next_amnt",lead("Amount").over(w)).show())

df.withColumn("prev_amount",lag(col("Amount")).over(w)).withColumn("amount_diff",col("Amount") - col("prev_amount")).show()





