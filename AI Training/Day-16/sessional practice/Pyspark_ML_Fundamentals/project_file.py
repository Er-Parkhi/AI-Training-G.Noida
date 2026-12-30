import pandas as pd
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
 
spark = (
    SparkSession.builder
    .appName("EmployeeDataFrame")
    .master("local[1]")
    .config("spark.sql.execution.arrow.pyspark.enabled", "true")
    .getOrCreate()
)
 
print("Sparks session created successfully")
print("Spark version:", spark.version)
 
data = [
    (101, "Rahul", "IT", 50000),
    (102, "priya", "HR", 45000),
    (103, "Amit", "IT", 60000),
    (104, "Neha", "Finance", 55000),
    (105, "Ravi", "HR", 40000),
]
 
columns = [
    "employee_id",
    "employee_name",
    "department",
    "salary",
]
 
# Passing a Pandas DataFrame uses Arrow directly in the JVM without spawning a child Python worker
df = spark.createDataFrame(pd.DataFrame(data, columns=columns))
df.show()
 
spark.stop()