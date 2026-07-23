"""Demo Glue ETL: reads a CSV of orders, writes a summary of totals by region."""
import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext

args = getResolvedOptions(sys.argv, ["JOB_NAME", "input_path", "output_path"])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

df = spark.read.option("header", True).csv(args["input_path"])
summary = df.groupBy("region").sum("order_total")
summary.write.mode("overwrite").parquet(args["output_path"])
