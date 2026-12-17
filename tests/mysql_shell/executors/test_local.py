# Copyright 2025 Canonical Ltd.
# See LICENSE file for licensing details.

import json
import os

import pytest

from helpers import build_local_executor
from mysql_shell.executors import LocalExecutor
from mysql_shell.executors.errors import ExecutionError


@pytest.mark.integration
class TestLocalExecutor:
    """Class to group all the LocalExecutor tests."""

    @pytest.fixture(scope="class")
    def executor(self):
        """Local executor fixture."""
        return build_local_executor(
            username=os.environ["MYSQL_USERNAME"],
            password=os.environ["MYSQL_PASSWORD"],
        )

    def _parse_exc_command(self, exc: ExecutionError) -> str:
        """Parse the execution error command."""
        return exc.__cause__.cmd[-1]

    def test_check_connection(self, executor: LocalExecutor):
        """Check the connection."""
        executor.check_connection()

    def test_check_connection_error(self, executor: LocalExecutor):
        """Check the connection when there is an error."""
        executor = build_local_executor(
            username="wrong_username",
            password="wrong_password",
        )

        try:
            executor.check_connection()
        except ExecutionError as e:
            assert "Access denied for user" in str(e)

    def test_execute_py(self, executor: LocalExecutor):
        """Test the execution of Python scripts."""
        result = executor.execute_py("print('hello world')")
        assert isinstance(result, str)
        assert result == "hello world"

        result = executor.execute_py("a = 1")
        assert isinstance(result, str)
        result = json.loads(result)
        assert isinstance(result, dict)

    def test_execute_py_error(self, executor: LocalExecutor):
        """Test the execution of Python scripts when there is an error."""
        try:
            executor.execute_py("syntax")
        except ExecutionError as e:
            assert "name 'syntax' is not defined" in str(e)

        executor = build_local_executor(
            username="wrong_username",
            password="wrong_password",
        )

        try:
            executor.execute_py("pass")
        except ExecutionError as e:
            assert "Access denied for user" in str(e)

    def test_execute_sql(self, executor: LocalExecutor):
        """Test the execution of SQL scripts."""
        rows = executor.execute_sql("SELECT 1")
        assert isinstance(rows, list)
        assert rows[0]["1"]

        rows = executor.execute_sql("SELECT user FROM mysql.user")
        assert isinstance(rows, list)
        assert any(row["user"] == "root" for row in rows)

    def test_execute_sql_error(self, executor: LocalExecutor):
        """Test the execution of SQL scripts when there is an error."""
        try:
            executor.execute_sql("SELECT")
        except ExecutionError as e:
            assert "You have an error in your SQL syntax" in str(e)

        executor = build_local_executor(
            username="wrong_username",
            password="wrong_password",
        )

        try:
            executor.execute_sql("SELECT 1")
        except ExecutionError as e:
            assert "Access denied for user" in str(e)

    def test_execute_sql_error_password(self, executor: LocalExecutor):
        """Test the execution of SQL scripts when there is an error involving passwords."""
        source_query = "ALTER USER `user`@`%` IDENTIFIED BY 'secret'"
        target_query = "ALTER USER `user`@`%` IDENTIFIED *****"

        try:
            executor.execute_sql(source_query)
        except ExecutionError as e:
            assert self._parse_exc_command(e) == target_query

        source_query = "ALTER USER `user`@`%` IDENTIFIED WITH 'caching_sha2_password' BY 'secret'"
        target_query = "ALTER USER `user`@`%` IDENTIFIED *****"

        try:
            executor.execute_sql(source_query)
        except ExecutionError as e:
            assert self._parse_exc_command(e) == target_query
