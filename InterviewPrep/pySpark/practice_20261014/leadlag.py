from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("lag-lead-practice").getOrCreate()

data = [
    (1, "2026-01-01", 100),
    (1, "2026-01-05", 150),
    (1, "2026-01-10", 120),
    (1, "2026-01-15", 200),

    (2, "2026-01-02", 200),
    (2, "2026-01-08", 250),
    (2, "2026-01-15", 300),

    (3, "2026-01-03", 500),
    (3, "2026-01-10", 400)
]

columns = ["CustomerID", "TransactionDate", "Amount"]

txn_df = spark.createDataFrame(data, columns)

txn_df = txn_df.withColumn(
    "TransactionDate",
    to_date("TransactionDate")
)

w = Window.partitionBy(col("CustomerID")).orderBy(col("TransactionDate").asc())
(txn_df.withColumn("PreviousAmount",lag("Amount").over(w))
 .withColumn("diffamount",col("Amount") - col("PreviousAmount"))).show()


w = Window.partitionBy(col("CustomerID")).orderBy(col("TransactionDate").asc())
(txn_df.withColumn("PreviousTransactionDate",lag("TransactionDate").over(w))
 .withColumn("Days",date_diff(col("TransactionDate"), col("PreviousTransactionDate")))).show()

data = [
    (1, "2026-01-01", 100),
    (1, "2026-01-05", 150),
    (1, "2026-01-10", 120),
    (1, "2026-01-15", 200),
    (2, "2026-01-02", 200),
    (2, "2026-01-08", 250),
    (2, "2026-01-15", 300)
]

columns = ["CustomerID", "TransactionDate", "Amount"]

txn_df = spark.createDataFrame(data, columns)

txn_df = txn_df.withColumn(
    "TransactionDate",
    to_date("TransactionDate")
)

w = Window.partitionBy("CustomerId").orderBy("TransactionDate").rowsBetween(Window.unboundedPreceding,Window.currentRow)
txn_df.withColumn("runningtotal",sum("Amount").over(w)).show()

w = Window.partitionBy("CustomerId").orderBy(col("TransactionDate").desc())
txn_df.withColumn("rnk",row_number().over(w)).filter(col("rnk") == 1).select("CustomerId","TransactionDate","Amount").show()

w = Window.partitionBy("CustomerId").orderBy(col("Amount").desc())
txn_df.withColumn("rnk",row_number().over(w)).filter(col("rnk") == 1).select("CustomerId","TransactionDate","Amount").show()