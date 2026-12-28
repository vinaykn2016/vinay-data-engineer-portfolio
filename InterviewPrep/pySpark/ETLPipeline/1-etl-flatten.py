from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Extract
def extract_data(spark, input_path):
    return spark.read.json(input_path)


# Transform
def transform_data(df):
    return (
        df.select(
            "user_id",
            "event_type",
            "timestamp",
            col("metadata.device").alias("device"),
            col("metadata.os").alias("os"),
            col("metadata.browser").alias("browser")
        )
    )

# Load
def load_data(df, output_path):
    df.write \
      .mode("overwrite") \
      .parquet(output_path)

# Main Driver
def main():

    spark = (
        SparkSession.builder
        .appName("JSON_Flatten_ETL")
        .getOrCreate()
    )

    input_path = r"C:/Users/VinayKN/PycharmProjects/de-portfolio/InterviewPrep/pySpark/ETLPipeline/datasets/1-flatten.json"

    output_path = r"C:/Users/VinayKN/PycharmProjects/de-portfolio/InterviewPrep/pySpark/ETLPipeline/output/events_parquet"

    # Extract
    raw_df = extract_data(
        spark,
        input_path
    )
    # Transform
    transformed_df = transform_data(raw_df)
    transformed_df.show()

    # Load
    load_data(
        transformed_df,
        output_path
    )

    spark.stop()

if __name__ == "__main__":
    main()