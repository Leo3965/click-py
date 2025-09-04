import pytest

from click.testing import CliRunner
from cli_tools.calculator import add


def test_add():
    runner = CliRunner()
    result = runner.invoke(add, ['1', '2'])
    assert result.exit_code == 0
    assert result.output == '3\n'


def test_add_verbose():
    runner = CliRunner()
    result = runner.invoke(add, ['1', '2', '-v'])
    assert result.exit_code == 0
    assert result.output == 'Adding 1 + 2 = 3\n'
