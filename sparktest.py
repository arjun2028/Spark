import pyspark


from pyspark.sql import SparkSession

spark=SparkSession.builder.appName('Test').getOrCreate()

import pandas as pd

df = pd.read_csv("Untitled.csv", delimiter=";")
print(type(df))
dfpyspark=spark.read.csv('Untitled.csv')
df=spark.read.option('header','true').csv('Untitled.csv',inferSchema=True)
print(df.printSchema())

df2=spark.read.csv('Untitled.csv',inferSchema=True,header=True)
print(df2.printSchema())


print(df.columns)
print(df2.select('NAME'))

print(df2.dtypes)
print(df2.describe().show())


print(df2.withColumn('AGEAFTER2',df2['Age']+2).show())

#print(dfpyspark.show())


#drop columns 

print(df2.drop('AGEAFTER2').show())


# rename column
df2.withColumnRenamed('Name','NewName').show()