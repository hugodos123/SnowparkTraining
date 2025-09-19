import pytest

from snowflake.snowpark.session import Session as Sp_Session
import os
import sys
from pathlib import Path


def pytest_sessionfinish(session, exitstatus):
    """
    Called after whole test run finished, right before
    returning the exit status to the system.
    """
    pytest.snowpark_session.getActiveSession().close()


def pytest_configure(config):
    """
    Set defaut configuration for the test

    :param config:
    :type config:
    :return:
    :rtype:
    """
    pytest.snowpark_session = Sp_Session.builder.config("local_testing", True).getOrCreate()
    current_dir = Path(os.path.dirname(os.path.realpath(__file__)))
    pytest.resource_dir = current_dir / "snowpark_personal_training" / "resources"
    data_dir = pytest.resource_dir / "data"
    for file_path in os.listdir(data_dir):
        pytest.snowpark_session.file.put(str(data_dir / file_path), "@mystage/data", auto_compress=False)
