import pyspark


from pyspark.sql import SparkSession

spark=SparkSession.builder.appName('Test').getOrCreate()

# import pandas as pd

# # df = pd.read_csv("Dataset2.csv", delimiter=";")
# # print(type(df))

# print(spark.read.csv('Dataset2.csv',header=True,inferSchema=True).show())

# df=spark.read.csv('Dataset2.csv',header=True,inferSchema=True)

# print(df.na.drop(how="any",thresh=2).show())



df=spark.read.csv('SalaryData.csv',header=True,inferSchema=True)


###salary of people less than 30000
print(df.columns)

print(df.filter("Salary<30000").select(['Salary','Experience','Age']).show())


