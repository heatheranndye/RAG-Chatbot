# Databricks notebook source
# DBTITLE 1,Install Pdfplumber and langchain
# MAGIC %pip install Pdfplumber langchain
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

# DBTITLE 1,List pdf files in Volume
import os
from pyspark.sql import SparkSession
from pyspark.sql.types import StringType

# Set the file path of the directory containing the .pdf files
directory_path = "/Volumes/llm/rag/pdf_vol"

# Get a list of all .pdf files in the directory
pdf_files = [filename for filename in os.listdir(directory_path) if filename.endswith(".pdf")]

# Create a SparkSession
spark = SparkSession.builder.getOrCreate()

# Create a DataFrame with the file names
df = spark.createDataFrame(pdf_files, StringType()).toDF("file_name")

# Show the DataFrame
df.show()
