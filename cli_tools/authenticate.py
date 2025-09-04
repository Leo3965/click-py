import click


@click.command()
@click.option('--username', '-u', prompt=True)
@click.option('--password', '-p', prompt=True, hide_input=True, confirmation_prompt=True)
def authenticate(username, password):
    """Provides user authentication"""
    click.echo(f"Logging in {username}")


@click.command()
def auth():
    """Provides user authentication"""
    username = click.prompt('username', type=str)
    password = click.prompt('password', type=str, hide_input=True, confirmation_prompt=True)

    if click.confirm('Are you an admin?'):
        admin_id = click.prompt('Admin ID', type=int, prompt_suffix='>')
        click.echo(f"Logging in as admin {username} ID = {admin_id}")
    else:
        click.echo(f"Logging in {username}")
