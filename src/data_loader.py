from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("E-commerse_Sales").master("local[*]").getOrCreate()

customers = spark.read.option("header", True).csv("..\data\customers.csv")
orderItems = spark.read.option("header", True).csv("..\data\order_items.csv")
orders = spark.read.option("header", True).csv("..\data\orders.csv")
products = spark.read.option("header", True).csv("..\data\products.csv")

# print("Customers : ", customers.count())
# print("Order Items : ", orderItems.count())
# print("Orders : ", orders.count())
# print("Products : ", products.count())