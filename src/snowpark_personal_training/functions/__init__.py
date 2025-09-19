from snowflake.snowpark import DataFrame
from functools import reduce


def reduce_transformations(input_df: DataFrame, func_list) -> DataFrame:
    """
    Get a list of functions to apply to an input dataframe. (Functions should be ordered within the list)

    :param input_df:
    :type input_df:
    :param func_list:
    :type func_list:
    :return:
    :rtype:
    """
    return reduce(lambda acc, func: func(acc), func_list, input_df)
