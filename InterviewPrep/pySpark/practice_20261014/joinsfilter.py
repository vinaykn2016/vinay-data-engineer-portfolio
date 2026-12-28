from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("joins-filter").getOrCreate()

employees = [
    (101, "Arun",   1, 6000, 201),
    (102, "Bharat", 2, 4500, 202),
    (103, "Charan", 1, 7500, 201),
    (104, "Deepa",  3, 5000, 203),
    (105, "Esha",   2, 4000, 202),
    (106, "Farhan", 4, 8000, 201)
]
emp_columns = [
    "EmpID",
    "EmpName",
    "DepartmentID",
    "Salary",
    "ManagerID"
]
emp_df = spark.createDataFrame(employees, emp_columns)
departments = [
    (1, "IT"),
    (2, "HR"),
    (3, "Finance"),
    (5, "Marketing")
]

dept_columns = [
    "DepartmentID",
    "DepartmentName"
]
dept_df = spark.createDataFrame(departments, dept_columns)

employee_manager = [
    (100, "John",  5000, 300),
    (200, "Sam",   6000, 300),
    (300, "Mike",  9000, 500),
    (400, "Sara",  7000, 500),
    (500, "David", 12000, None)
]

columns = [
    "EmpID",
    "EmpName",
    "Salary",
    "ManagerID"
]

manager_df = spark.createDataFrame(employee_manager, columns)

(emp_df.join(dept_df,emp_df.DepartmentID == dept_df.DepartmentID,"inner").
 select("EmpId","EmpName",emp_df.DepartmentID,"Salary")).show()

(emp_df.join(dept_df,emp_df.DepartmentID == dept_df.DepartmentID,"left").
 select("EmpId","EmpName",emp_df.DepartmentId,dept_df.DepartmentName)).show()

(emp_df.join(dept_df,emp_df.DepartmentID == dept_df.DepartmentID,"Right").
 select("EmpId","EmpName",emp_df.DepartmentId,dept_df.DepartmentName)).show()


(emp_df.join(dept_df,emp_df.DepartmentID == dept_df.DepartmentID,"Full_outer").
 select("EmpId","EmpName",emp_df.DepartmentId,dept_df.DepartmentName)).show()

(emp_df.join(dept_df,emp_df.DepartmentID == dept_df.DepartmentID,"left_anti").
 select("EmpId","EmpName",emp_df.DepartmentId,dept_df.DepartmentName)).show()

(emp_df.join(dept_df,emp_df.DepartmentID == dept_df.DepartmentID,"left_semi").
 select("EmpId","EmpName",emp_df.DepartmentId,dept_df.DepartmentName)).show()

(dept_df.join(emp_df,emp_df.DepartmentID == dept_df.DepartmentID,"left_semi").
 select("EmpId","EmpName",emp_df.DepartmentId,dept_df.DepartmentName)).show()

emp_df.join(dept_df,"DepartmentId","inner").filter(emp_df.Salary > 6000).show()

emp_df.join(dept_df,"DepartmentId","inner").groupby(dept_df.DepartmentName).agg(sum("Salary")).show()

dept_df.join(emp_df,"DepartmentId","left").groupBy(dept_df.DepartmentName).agg(count("EmpId")).show()

manager_df.join(manager_df,"EmpID"=="ManagerId","left").select(col("EmpId").alias("name"),
                                                               col("EmpId").alias("managername")).show()
manager_df.alias("m").join(manager_df.alias("e"),"ManagerId"=="EmpId").filter(e.Salary > m.Salary)

manager_df.alias("m").join(manager_df.alias("e"),"ManagerId"== "EmpId").groupBy(col("m.empName")).agg(count(col("e.EmpId"))).show()

customer_df.join(order_df,"CustomerID","left_anti").show()





