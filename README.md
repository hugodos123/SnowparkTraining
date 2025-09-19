# Presentation
___

This project is a personal repository which I tests different functionalities.

The idea is just to get some understanding about Snowpark, how to code it, making some tests and set up a project ready to be deployed in Snowflake.

# Notes
___

## Local testing reviews
___
The default local testing package in Snowpark (provided by Snowflake) have some functionalities disables :
- Can't inferSchema for raw text format (CSV, JSON)
- Can't run snowpark.sql

Some functionalities that I would consider as powerful in Spark are not present in Spark :
- coalesce and repartition for DataFrame
- have all the columns datatypes set up as string
  - It may sound stupid but in my opinion before having all the data with all the schemas defined correctly, I prefer to have the columns in String then later convert it to the target datatypes
