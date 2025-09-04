import click


@click.command()
@click.option('--username', '-u', prompt=True)
@click.option('--password', '-p', prompt=True, hide_input=True, confirmation_prompt=True)
def auth(username, password):
    """Provides user authentication"""
    click.echo(f"Logging in {username}")
