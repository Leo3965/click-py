import click


@click.command()
@click.argument('name')
@click.option('--lang', '-l',
              help='Language to greet in',
              default='en',
              type=click.Choice(['pt', 'en', 'es']),
              )
@click.option('--say-it',
              type=int,
              default=1,
              help='Number of times to greet',
              )
def greet(name, lang, say_it):
    """Displays a greeting to the user"""
    greeting = 'Hello' if lang == 'en' else 'Olá' if lang == 'pt' else 'Hola'
    for _ in range(say_it):
        click.echo(f"{greeting} {name}")
