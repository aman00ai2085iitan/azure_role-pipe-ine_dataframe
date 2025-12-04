from pyspark.sql import Row

data = [
    Row(emp_id=1, name="Alice", department="HR", salary=60000),
    Row(emp_id=2, name="Bob", department="Engineering", salary=80000),
    Row(emp_id=3, name="Charlie", department="Finance", salary=70000),
    Row(emp_id=4, name="Diana", department="Engineering", salary=85000),
    Row(emp_id=5, name="Eve", department="HR", salary=62000)
]
#deie data frame schema 
df = spark.createDataFrame(data)
df.createOrReplaceTempView("employee")
display(df)