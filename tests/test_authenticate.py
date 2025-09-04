import pytest


from click.testing import CliRunner

from cli_tools.authenticate import auth


def test_non_admin_auth():
    # arrange
    runner = CliRunner()
    prompt_inputs = '\n'.join([
      'leo',
      'test',
      'test',
      'N'
    ])

    # act
    result = runner.invoke(auth, input=prompt_inputs)

    # asserts
    assert result.exit_code == 0

    expected_output = '\n'.join([
      'username: leo',
      'password: ',
      'Repeat for confirmation: ',
      'Are you an admin? [y/N]: N',
      'Logging in leo',
      ''
    ])
    assert result.output == expected_output


def test_admin_auth():
    # arrange
    runner = CliRunner()
    prompt_inputs = '\n'.join([
      'leo',
      'test',
      'test',
      'y',
      '207'
    ])

    # act
    result = runner.invoke(auth, input=prompt_inputs)

    # asserts
    assert result.exit_code == 0
    expected_output = '\n'.join([
      'username: leo',
      'password: ',
      'Repeat for confirmation: ',
      'Are you an admin? [y/N]: y',
      'Admin ID> 207',
      'Logging in as admin leo ID = 207',
      ''
    ])
    assert result.output == expected_output
