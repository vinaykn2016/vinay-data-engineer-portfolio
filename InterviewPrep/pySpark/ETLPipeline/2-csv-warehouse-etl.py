from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import SparkSession

def extract(spark,input):
    return spark.read.csv(input,header=True,inferSchema=True)

def Transform(df:DataFrame):
    df.withColumn("name",trim("name"))\
    .withColumn("age",col("age").cast("int"))\
    .withColumn("city",col("city").cast("city"))\
    .withColumn("signup_date",col("signup_date"))\
    .filter(col("age") >= 18).show()

def Load(df:DataFrame):
    df.write.parquet("csvwarehouse")

def main():
    spark = SparkSession.builder.appName("csvwarehouse").getOrCreate()

    input = r"C:/Users/VinayKN/PycharmProjects/de-portfolio/InterviewPrep/pySpark/ETLPipeline/datasets/2-csvwarehouse.json"
    output = r"C:/Users/VinayKN/PycharmProjects/de-portfolio/InterviewPrep/pySpark/ETLPipeline/output/csv_warehouse_parquet"

    df = extract(spark,input)
    tdf = Transform(df)
    Load(tdf)
    

if __name__ == "__main__":
    main()