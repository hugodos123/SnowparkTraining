# Import the Session class from the snowflake.snowpark.session module
from snowflake.snowpark.session import Session
from snowflake.snowpark.functions import col, udf
from snowflake.snowpark.types import StringType
import os

# Step 1: Import Libraries ==============================


# Create Session object
def create_session_object():
    # Define the connection parameters
    connection_parameters = {
        "account": os.getenv("SNOWFLAKE_ACCOUNT"),
        "user": os.getenv("SNOWFLAKE_USERNAME"),
        "password": os.getenv("SNOWFLAKE_PASSWORD"),
        "role": os.getenv("SNOWFLAKE_ROLE"),
        "warehouse": os.getenv("SNOWFLAKE_WAREHOUSE"),
        "database": os.getenv("SNOWFLAKE_DATABASE"),
        "schema": os.getenv("SNOWFLAKE_SCHEMA"),
    }

    # Create the session object with the provided connection parameters
    session = Session.builder.configs(connection_parameters).create()

    # Print the contents of your session object
    print(session)

    return session


def process_data(session_to_use):
    """This function reads and shows data from our SAMPLE_TABLE."""

    print("Starting data processing...")

    # Read the table into a DataFrame

    df_table = session_to_use.table("SAMPLE_TABLE")

    # Show the first 10 rows of the table

    print("Showing a sample of SAMPLE_TABLE:")

    df_table.show()

    # Create a new, filtered DataFrame

    df_filtered = df_table.filter(col("CS_BILL_CUSTOMER_SK") > 6000000)

    # Show the first 10 rows of the filtered data

    print("Showing a sample of the filtered data:")

    df_filtered.show()

    print("Data processing function finished.")


# Function call
session = create_session_object()


@udf(name="capitalize_first_temp", return_type=StringType(), replace=True)
def capitalize_first(s: str) -> str:
    return s.capitalize()


# Create a DataFrame with a sample string
df = session.create_dataframe([["snowflake"]]).to_df("example_column")

# Apply the UDF to the DataFrame
df_with_udf = df.select(capitalize_first(col("example_column")))

# Display result
df_with_udf.show()
