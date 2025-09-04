import click


@click.command()
@click.argument('name')
@click.option('--lang', '-l',
              help='Language to greet in',
              default='en',
              type=click.Choice(['pt', 'en', 'es']),
              )
def greet(name, lang):
    """Displays a greeting to the user"""
    greeting = 'Hello' if lang == 'en' else 'Olá' if lang == 'pt' else 'Hola'
    click.echo(f"{greeting} {name}")
