
import os
import sys

# Run the tests from the project root directory
sys.path.append(os.getcwd())

import datetime
from src.utils.datetime_utils import timestamp_to_date_col
from pyspark.sql import SparkSession

# pytest tests/test_datetime_utils.py to test the files
# pytest tests/test_citibike_utils.py
# pytest tests/test_datetime_utils.py::test_timestamp_to_date_col
# pytest --cov=src --cov-report=term-missing
# pytest --cov=src --cov-report=term - to run coverage report and display result in console
# pytest --cov=src --cov-report=term --cov-report=html - to run coverage report and display result in html
# open the html test coverage report by using open htmlcov/index.html


def test_timestamp_to_date_col(spark: SparkSession): #the argument is injected from the spark fixture in conftest.py

    # Create a DataFrame with a known timestamp column using a datetime object
      # Create a Spark session
    # try:
    #     from databricks.connect import DatabricksSession
    #     spark = DatabricksSession.builder.getOrCreate()

    # except ImportError:
    #     try:
    #         from pyspark.sql import SparkSession
    #         spark = SparkSession.builder.getOrCreate()

    #     except:
    #         raise ImportError(
    #             "Neither Databricks Session or Spark Session are available"
    #         )
        
    data = [(datetime.datetime(2025, 4, 10, 10, 30, 0),)]
    schema = "ride_timestamp timestamp"
    df = spark.createDataFrame(data, schema=schema)

    # Use the utility to add a date column
    result_df = timestamp_to_date_col(
        spark, df, "ride_timestamp", "ride_date"
    )

    # Assert that the extracted date matches the expected value
    row = result_df.select("ride_date").first()

    expected_date = datetime.date(2025, 4, 10)  # Expected: 2025-04-10

    assert row["ride_date"] == expected_date