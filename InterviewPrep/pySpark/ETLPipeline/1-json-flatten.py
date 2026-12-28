"""SON Event Flattening
The frontend team sends user interaction events as newline-delimited JSON (JSON Lines format). Each event contains nested device information inside a metadata object. The analytics team's BI tool requires a flat table with device info as separate columns -- it cannot query nested structures.

Source File
A JSON Lines file events.json is available at the provided input path. Each line is a JSON object with:

user_id (integer): Unique user identifier
event_type (string): Type of event (click, pageview, scroll, etc.)
timestamp (string): Event time in YYYY-MM-DD HH:mm:ss format
metadata (object): Nested object containing:
device (string): Device type (mobile, desktop, tablet)
os (string): Operating system
browser (string): Browser name
Business Rules
The output must be a flat table with no nested columns
Device type, operating system, and browser must each be their own top-level column
Final columns: user_id, event_type, timestamp, device, os, browser
Write the result as Parquet"""
import os

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

print(os.getcwd())
print(os.path.exists("C:/Users/VinayKN/PycharmProjects/de-portfolio/InterviewPrep/pySpark/ETLPipeline/datasets/1-flatten.json"))

spark = SparkSession.builder.appName("flattenjson").getOrCreate()
input_path= "C:/Users/VinayKN/PycharmProjects/de-portfolio/InterviewPrep/pySpark/ETLPipeline/datasets/1-flatten.json"

df = spark.read.json(input_path)
df1 = df.withColumn("browser",col("metadata.browser"))\
.withColumn("os",col("metadata.os"))\
.withColumn("device",col("metadata.device"))\
    .select("event_type","timestamp","user_id","browser","os","device")

df1.show()

