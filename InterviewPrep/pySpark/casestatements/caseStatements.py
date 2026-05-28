# The pay should be calculated as follows:
#
# If an employee works less than or equal to 40 hours,
# their pay is equal to the product of the hours worked and the hourly rate.
# If an employee works more than 40 hours,
# they are paid the regular hourly rate for the first 40 hours and 1.5 times
# the hourly rate for any hours worked above 40

from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("casestatements").getOrCreate()

emp_schema = StructType([
    StructField("employee_id", IntegerType(), True),
    StructField("name", StringType(), True),
    StructField("age", IntegerType(), True),
    StructField("position", StringType(), True)
])

emp_data = [
    (1, "Alice", 30, "Engineer"),
    (2, "Bob", 35, "Manager"),
    (3, "Charlie", 28, "Analyst"),
    (4, "vinay", 28, "Analyst")

]
pay_schema = StructType([
    StructField("employee_id", IntegerType(), True),
    StructField("hours_worked", FloatType(), True),
    StructField("hourly_rate", FloatType(), True)
])

pay_data = [
    (1, 160.0, 50.0),
    (2, 150.0, 70.0),
    (3, 170.0, 40.0),
    (4, 45.0, 30.0)

]
emp_df = spark.createDataFrame(emp_data, emp_schema)
pay_df = spark.createDataFrame(pay_data, pay_schema)

# empid,name,position,pay

paydf_1 = pay_df.withColumn("pay",
                            when(col("hours_worked") < 40, col("hours_worked") * col("hourly_rate")) \
                            .when(col("hours_worked") > 40,
                            40 * col("hourly_rate") + ((col("hours_worked") - 40) * col("hourly_rate") * 1.5)) \
                            .otherwise(0)
                            )



emp_df.join(paydf_1,emp_df["employee_id"] == paydf_1["employee_id"],"inner")\
    .select(emp_df["employee_id"],"name","age","pay").show()


