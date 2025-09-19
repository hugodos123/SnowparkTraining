import pytest
from pytest import snowpark_session, resource_dir
from unittest import TestCase
from snowflake.snowpark import DataFrame
import snowflake.snowpark.functions as sp_func
import snowflake.snowpark.types as sp_types
from snowpark_personal_training.functions import reduce_transformations


class TestFunctions(TestCase):
    """
    Test the functions defined in our personal training
    """

    def setUp(self):
        schema = sp_types.StructType(
            [
                sp_types.StructField("product", sp_types.StringType()),
                sp_types.StructField("price", sp_types.IntegerType()),
                sp_types.StructField("tag", sp_types.StringType()),
            ]
        )
        self.custom_sales_df: DataFrame = (
            snowpark_session.read.option("SKIP_HEADER", 1).schema(schema).csv("@mystage/data/customer_sales_data.csv")
        )
        self.custom_sales_df.show()

    def test_setup_dataframes(self):
        assert self.custom_sales_df.count() == 5

    def test_reduce_function(self):
        def filter_out_inferior_func(input_df: DataFrame, column_name: str, value: int) -> DataFrame:
            """
            A simple filter out function

            :param input_df:
            :type input_df:
            :param column_name:
            :type column_name:
            :param value:
            :type value:
            :return:
            :rtype:
            """
            return input_df.filter(sp_func.col(column_name) >= value)

        def sum_func(input_df: DataFrame, agg_column_name: str, sum_colum_name: str) -> DataFrame:
            """
            Just make a common sum

            :param input_df:
            :type input_df:
            :param agg_column_name:
            :type agg_column_name:
            :param sum_colum_name:
            :type sum_colum_name:
            :return:
            :rtype:
            """
            return input_df.groupBy(sp_func.col(agg_column_name)).agg(sp_func.sum(sum_colum_name).alias("total_price"))

        function_1 = lambda input_df: filter_out_inferior_func(input_df=input_df, column_name="price", value=50)
        function_2 = lambda input_df: sum_func(input_df=input_df, agg_column_name="tag", sum_colum_name="price")
        function_list = [function_1, function_2]
        result_df = reduce_transformations(input_df=self.custom_sales_df, func_list=function_list)
        result_df.show()
        assert result_df.count() == 2
        assert result_df.columns == ["TAG", "TOTAL_PRICE"] # snowflake convert all columns as UPPER_SNAKE_CASE string
