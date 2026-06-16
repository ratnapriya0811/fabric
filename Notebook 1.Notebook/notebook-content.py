# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "61648b0b-79eb-4199-8101-ee082c220bff",
# META       "default_lakehouse_name": "Ratna_FabricTraining_LH",
# META       "default_lakehouse_workspace_id": "a73442ad-f17f-413d-bf13-254c9ba25f4c",
# META       "known_lakehouses": [
# META         {
# META           "id": "61648b0b-79eb-4199-8101-ee082c220bff"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!
from pyspark.sql.functions import col, date_format
from pyspark.sql.types import DateType

# Read data from managed table
df = spark.sql("SELECT * FROM orders_table")

# Convert order_date column to DateType
df = df.withColumn("order_date", col("order_date").cast(DateType()))

# Create year_month column
df = df.withColumn("year_month", date_format(col("order_date"), "yyyy-MM"))

# Display schema
df.printSchema()

# Display first 10 rows
display(df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Write dataframe as Delta table

df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("orders_bronze")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC DESCRIBE DETAIL orders_bronze

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC OPTIMIZE orders_bronze
# MAGIC ZORDER BY (order_date)

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC VACUUM orders_bronze RETAIN 168 HOURS

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC DESCRIBE HISTORY orders_bronze

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC ANALYZE TABLE orders_bronze COMPUTE STATISTICS

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
